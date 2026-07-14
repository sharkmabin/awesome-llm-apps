import numpy as np
import faiss
import time


dimension = 128
nb_vectors = 10000
np.random.seed(42)
database = np.random.random((nb_vectors, dimension)).astype("float32")
query = np.random.random((1, dimension)).astype("float32")

start_time = time.time()
index = faiss.IndexFlatL2(dimension)
index.add(database)
print(f"索引构建耗时 {time.time() - start_time:.4f} 秒")
print(f"索引包含 {index.ntotal} 个向量")

k = 5
start_time = time.time()
distances, indices = index.search(query, k)
print(f"搜索完成耗时 {time.time() - start_time:.4f} 秒")
print("\n搜索结果：")
print("查询向量找到这些最近邻（索引）：", indices[0])
print("使用这些距离：", distances[0])
print("\nFAISS 运行正常！")
