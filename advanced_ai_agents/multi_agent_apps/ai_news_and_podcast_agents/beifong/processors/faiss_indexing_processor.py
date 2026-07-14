import os
import time
import argparse
import numpy as np
import faiss
from db.config import get_tracking_db_path, get_faiss_db_path
from db.connection import db_connection, execute_query


def initialize_faiss_index(dimension=1536, index_path=None, index_type="hnsw", n_list=100):
    if index_path and os.path.exists(index_path):
        print(f"正在从 {index_path} 加载现有的 FAISS 索引")
        try:
            index = faiss.read_index(index_path)
            print(f"已加载包含 {index.ntotal} 个向量的索引")
            return index
        except Exception as e:
            print(f"加载 FAISS 索引时出错: {str(e)}")
            print("正在创建新的索引")
    print(f"正在创建维度为 {dimension}、类型为 {index_type} 的新 FAISS 索引")
    if index_type == "flat":
        return faiss.IndexFlatL2(dimension)

    elif index_type == "ivfflat":
        quantizer = faiss.IndexFlatL2(dimension)
        index = faiss.IndexIVFFlat(quantizer, dimension, n_list)
        print("使用随机向量训练 IVF 索引...")
        train_size = max(10000, n_list * 10)
        train_vectors = np.random.random((train_size, dimension)).astype(np.float32)
        index.train(train_vectors)
        index.nprobe = min(10, n_list // 10)
        return index
    elif index_type == "ivfpq":
        quantizer = faiss.IndexFlatL2(dimension)
        m = 16
        bits = 8
        index = faiss.IndexIVFPQ(quantizer, dimension, n_list, m, bits)
        print("使用随机向量训练 IVF-PQ 索引...")
        train_size = max(10000, n_list * 10)
        train_vectors = np.random.random((train_size, dimension)).astype(np.float32)
        index.train(train_vectors)
        index.nprobe = min(10, n_list // 10)
        return index
    elif index_type == "hnsw":
        m = 32
        ef_construction = 100
        index = faiss.IndexHNSWFlat(dimension, m)
        index.hnsw.efConstruction = ef_construction
        index.hnsw.efSearch = 64
        return index
    else:
        print(f"未知的索引类型 '{index_type}'，回退到 IVF Flat")
        quantizer = faiss.IndexFlatL2(dimension)
        index = faiss.IndexIVFFlat(quantizer, dimension, n_list)
        print("使用随机向量训练 IVF 索引...")
        train_size = max(10000, n_list * 10)
        train_vectors = np.random.random((train_size, dimension)).astype(np.float32)
        index.train(train_vectors)
        index.nprobe = min(10, n_list // 10)
        return index


def save_faiss_index(index, index_path):
    try:
        index_dir = os.path.dirname(index_path)
        os.makedirs(index_dir, exist_ok=True)
        temp_path = f"{index_path}.tmp"
        faiss.write_index(index, temp_path)
        os.replace(temp_path, index_path)
        print(f"FAISS 索引已保存到 {index_path}")
        return True
    except Exception as e:
        print(f"保存 FAISS 索引时出错: {str(e)}")
        return False


def save_id_mapping(id_map, mapping_path):
    try:
        mapping_dir = os.path.dirname(mapping_path)
        os.makedirs(mapping_dir, exist_ok=True)
        np.save(mapping_path, np.array(id_map))
        print(f"ID映射已保存到{mapping_path}")
        return True
    except Exception as e:
        print(f"保存 ID 映射时出错: {str(e)}")
        try:
            print("正在尝试替代保存方法...")
            simple_path = os.path.join(mapping_dir, "article_id_map.npy")
            np.save(simple_path, np.array(id_map))
            print(f"ID映射已保存到{simple_path}（替代路径）")
            return True
        except Exception as e:
            print(f"备用保存方法也失败了：{str(e)}")
            return False


def load_id_mapping(mapping_path):
    if os.path.exists(mapping_path):
        try:
            return np.load(mapping_path).tolist()
        except Exception as e:
            print(f"加载 ID 映射时出错: {str(e)}")
    return []


def get_embeddings_not_in_index(tracking_db_path, limit=100):
    query = """
    SELECT ae.id, ae.article_id, ae.embedding, ae.embedding_model
    FROM article_embeddings ae
    WHERE ae.in_faiss_index = 0
    LIMIT ?
    """
    return execute_query(tracking_db_path, query, (limit,), fetch=True)


def mark_embeddings_as_indexed(tracking_db_path, embedding_ids):
    if not embedding_ids:
        return 0
    with db_connection(tracking_db_path) as conn:
        cursor = conn.cursor()
        placeholders = ",".join(["?"] * len(embedding_ids))
        query = f"""
        UPDATE article_embeddings 
        SET in_faiss_index = 1 
        WHERE id IN ({placeholders})
        """
        cursor.execute(query, embedding_ids)
        conn.commit()
        return cursor.rowcount


def add_embeddings_to_index(embeddings_data, faiss_index, id_map):
    if not embeddings_data:
        return 0, []
    embeddings = []
    article_ids = []
    embedding_ids = []
    for data in embeddings_data:
        try:
            embedding_blob = data["embedding"]
            embedding = np.frombuffer(embedding_blob, dtype=np.float32)

            if embedding.shape[0] != faiss_index.d:
                print(f"嵌入维度不匹配：期望 {faiss_index.d}，得到 {embedding.shape[0]}")
                continue
            embeddings.append(embedding)
            article_ids.append(data["article_id"])
            embedding_ids.append(data["id"])
        except Exception as e:
            print(f"处理嵌入 {data['id']} 时出错: {str(e)}")
    if not embeddings:
        return 0, []
    try:
        embeddings_array = np.vstack(embeddings).astype(np.float32)
        faiss_index.add(embeddings_array)
        for article_id in article_ids:
            id_map.append(article_id)
        print(f"已将{len(embeddings)}嵌入添加到FAISS索引")
        return len(embeddings), embedding_ids
    except Exception as e:
        print(f"向 FAISS 索引添加嵌入时出错：{str(e)}")
        return 0, []


def process_embeddings_for_indexing(
    tracking_db_path=None,
    index_path=None,
    mapping_path=None,
    batch_size=100,
    index_type="ivfflat",
    n_list=100,
):
    if tracking_db_path is None:
        tracking_db_path = get_tracking_db_path()
    index_dir = os.path.dirname(index_path)
    os.makedirs(index_dir, exist_ok=True)
    id_map = load_id_mapping(mapping_path)
    with db_connection(tracking_db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("""
        SELECT name FROM sqlite_master 
        WHERE type='table' AND name='article_embeddings'
        """)
        table_exists = cursor.fetchone() is not None

        if not table_exists:
            print("article_embeddings 表不存在。请先运行 embedding_processor。")
            return {"processed": 0, "added": 0, "errors": 0, "total_vectors": 0, "status": "table_missing"}
    sample_query = """
    SELECT embedding FROM article_embeddings LIMIT 1
    """
    sample = execute_query(tracking_db_path, sample_query, fetch=True, fetch_one=True)
    if not sample:
        print("数据库中未找到嵌入向量")
        default_dimension = 1536
        print(f"使用默认尺寸：{default_dimension}")

        faiss_index = initialize_faiss_index(
            dimension=default_dimension, index_path=index_path if os.path.exists(index_path) else None, index_type=index_type, n_list=n_list
        )
        return {
            "processed": 0,
            "added": 0,
            "errors": 0,
            "total_vectors": faiss_index.ntotal if hasattr(faiss_index, "ntotal") else 0,
            "status": "no_embeddings",
        }
    embedding_dimension = len(np.frombuffer(sample["embedding"], dtype=np.float32))
    print(f"检测到的嵌入维度: {embedding_dimension}")
    faiss_index = initialize_faiss_index(dimension=embedding_dimension, index_path=index_path, index_type=index_type, n_list=n_list)
    embeddings_data = get_embeddings_not_in_index(tracking_db_path, limit=batch_size)
    if not embeddings_data:
        print("索引中无新嵌入需要添加")
        return {"processed": 0, "added": 0, "errors": 0, "total_vectors": faiss_index.ntotal, "status": "no_new_embeddings"}
    added_count, embedding_ids = add_embeddings_to_index(embeddings_data, faiss_index, id_map)
    if added_count > 0:
        save_faiss_index(faiss_index, index_path)
        save_id_mapping(id_map, mapping_path)
        marked_count = mark_embeddings_as_indexed(tracking_db_path, embedding_ids)
        print(f"已在数据库中标记 {marked_count} 嵌入为已索引")
    stats = {
        "processed": len(embeddings_data),
        "added": added_count,
        "errors": len(embeddings_data) - added_count,
        "total_vectors": faiss_index.ntotal,
        "index_type": index_type,
        "status": "success",
    }
    return stats


def process_in_batches(
    tracking_db_path=None,
    index_path=None,
    mapping_path=None,
    batch_size=100,
    total_batches=5,
    delay_between_batches=2,
    index_type="ivfflat",
    n_list=100,
):
    if tracking_db_path is None:
        tracking_db_path = get_tracking_db_path()
    total_stats = {"processed": 0, "added": 0, "errors": 0, "index_type": index_type}
    for i in range(total_batches):
        print(f"\n处理批次 {i + 1}/{total_batches}")
        batch_stats = process_embeddings_for_indexing(
            tracking_db_path=tracking_db_path,
            index_path=index_path,
            mapping_path=mapping_path,
            batch_size=batch_size,
            index_type=index_type,
            n_list=n_list,
        )
        total_stats["processed"] += batch_stats["processed"]
        total_stats["added"] += batch_stats["added"]
        total_stats["errors"] += batch_stats["errors"]
        if "total_vectors" in batch_stats:
            total_stats["total_vectors"] = batch_stats["total_vectors"]
        if batch_stats["processed"] == 0:
            print("无更多嵌入需要处理")
            break
        if i < total_batches - 1:
            print(f"等待 {delay_between_batches} 秒后进行下一批...")
            time.sleep(delay_between_batches)
    return total_stats


def print_stats(stats):
    print("\nFAISS 索引统计信息：")
    print(f"已处理总嵌入数：{stats['processed']}")
    print(f"已成功添加到索引: {stats['added']}")
    print(f"错误：{stats['errors']}")
    if "total_vectors" in stats:
        print(f"索引中向量总数: {stats['total_vectors']}")
    if "index_type" in stats:
        print(f"索引类型：{stats['index_type']}")
        if stats["index_type"] == "flat":
            print("索引性能：最准确但大型数据集搜索最慢")
        elif stats["index_type"] == "ivfflat":
            print("索引性能：准确性和速度的良好平衡")
        elif stats["index_type"] == "ivfpq":
            print("索引性能：内存高效，适合超大数据集")
        elif stats["index_type"] == "hnsw":
            print("索引性能：优秀搜索速度与良好准确性")


def parse_arguments():
    parser = argparse.ArgumentParser(description="Process embeddings and add to FAISS index")
    parser.add_argument(
        "--batch_size",
        type=int,
        default=100,
        help="Number of embeddings to process in each batch",
    )
    parser.add_argument(
        "--index_path",
        default="databases/faiss/article_index.faiss",
        help="Path to save the FAISS index",
    )
    parser.add_argument(
        "--mapping_path",
        default="databases/faiss/article_id_map.npy",
        help="Path to save the ID mapping file",
    )
    parser.add_argument(
        "--index_type",
        choices=["flat", "ivfflat", "ivfpq", "hnsw"],
        default="hnsw",
        help="Type of FAISS index to create",
    )
    parser.add_argument(
        "--n_list",
        type=int,
        default=100,
        help="Number of clusters for IVF-based indexes",
    )
    parser.add_argument(
        "--total_batches",
        type=int,
        default=5,
        help="Total number of batches to process",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_arguments()
    index_path, mapping_path = get_faiss_db_path()
    index_path = args.index_path or index_path
    mapping_path = args.mapping_path or mapping_path
    stats = process_in_batches(
        batch_size=args.batch_size,
        index_path=index_path,
        mapping_path=mapping_path,
        total_batches=args.total_batches,
        index_type=args.index_type,
        n_list=args.n_list,
    )
