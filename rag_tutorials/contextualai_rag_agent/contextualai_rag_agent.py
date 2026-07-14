import os
import tempfile
import time
from typing import List, Optional, Tuple, Any

import streamlit as st
import requests
import json
import re
from contextual import ContextualAI


def init_session_state() -> None:
    if "api_key_submitted" not in st.session_state:
        st.session_state.api_key_submitted = False
    if "contextual_api_key" not in st.session_state:
        st.session_state.contextual_api_key = ""
    if "base_url" not in st.session_state:
        st.session_state.base_url = "https://api.contextual.ai/v1"
    if "agent_id" not in st.session_state:
        st.session_state.agent_id = ""
    if "datastore_id" not in st.session_state:
        st.session_state.datastore_id = ""
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "processed_file" not in st.session_state:
        st.session_state.processed_file = False
    if "last_raw_response" not in st.session_state:
        st.session_state.last_raw_response = None
    if "last_user_query" not in st.session_state:
        st.session_state.last_user_query = ""


def sidebar_api_form() -> bool:
    with st.sidebar:
        st.header("API 和资源设置")

        if st.session_state.api_key_submitted:
            st.success("API 已验证")
            if st.button("重置设置"):
                st.session_state.clear()
                st.rerun()
            return True

        with st.form("contextual_api_form"):
            api_key = st.text_input("上下文 AI API 密钥", type="password")
            base_url = st.text_input(
                "基础URL",
                value=st.session_state.base_url,
                help="包含/v1（例如https://api.contextual.ai/v1）",
            )
            existing_agent_id = st.text_input("现有智能体 ID（可选）")
            existing_datastore_id = st.text_input("现有数据存储 ID（可选）")

            if st.form_submit_button("Save & Verify"):
                try:
                    client = ContextualAI(api_key=api_key, base_url=base_url)
                    _ = client.agents.list()

                    st.session_state.contextual_api_key = api_key
                    st.session_state.base_url = base_url
                    st.session_state.agent_id = existing_agent_id
                    st.session_state.datastore_id = existing_datastore_id
                    st.session_state.api_key_submitted = True

                    st.success("凭证验证成功！")
                    st.rerun()
                except Exception as e:
                    st.error(f"凭证验证失败：{str(e)}")
        return False


def ensure_client():
    if not st.session_state.get("contextual_api_key"):
        raise ValueError("未提供上下文 AI API 密钥")
    return ContextualAI(api_key=st.session_state.contextual_api_key, base_url=st.session_state.base_url)


def create_datastore(client, name: str) -> Optional[str]:
    try:
        ds = client.datastores.create(name=name)
        return getattr(ds, "id", None)
    except Exception as e:
        st.error(f"创建数据存储失败: {e}")
        return None


ALLOWED_EXTS = {".pdf", ".html", ".htm", ".mhtml", ".doc", ".docx", ".ppt", ".pptx"}

def upload_documents(client, datastore_id: str, files: List[bytes], filenames: List[str], metadata: Optional[dict]) -> List[str]:
    doc_ids: List[str] = []
    for content, fname in zip(files, filenames):
        try:
            ext = os.path.splitext(fname)[1].lower()
            if ext not in ALLOWED_EXTS:
                st.error(f"不支持的文件扩展名 {fname}。允许的: {sorted(ALLOWED_EXTS)}")
                continue
            with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
                tmp.write(content)
                tmp_path = tmp.name
            with open(tmp_path, "rb") as f:
                if metadata:
                    result = client.datastores.documents.ingest(datastore_id, file=f, metadata=metadata)
                else:
                    result = client.datastores.documents.ingest(datastore_id, file=f)
                doc_ids.append(getattr(result, "id", ""))
        except Exception as e:
            st.error(f"上传 {fname} 失败: {e}")
        finally:
            try:
                os.unlink(tmp_path)
            except Exception:
                pass
    return doc_ids


def wait_until_documents_ready(api_key: str, datastore_id: str, base_url: str, max_checks: int = 30, interval_sec: float = 5.0) -> None:
    url = f"{base_url.rstrip('/')}/datastores/{datastore_id}/documents"
    headers = {"Authorization": f"Bearer {api_key}"}

    for _ in range(max_checks):
        try:
            resp = requests.get(url, headers=headers, timeout=30)
            if resp.status_code == 200:
                docs = resp.json().get("documents", [])
                if not any(d.get("status") in ("processing", "pending") for d in docs):
                    return
            time.sleep(interval_sec)
        except Exception:
            time.sleep(interval_sec)


def create_agent(client, name: str, description: str, datastore_id: str) -> Optional[str]:
    try:
        agent = client.agents.create(name=name, description=description, datastore_ids=[datastore_id])
        return getattr(agent, "id", None)
    except Exception as e:
        st.error(f"创建智能体失败： {e}")
        return None


def query_agent(client, agent_id: str, query: str) -> Tuple[str, Any]:
    try:
        resp = client.agents.query.create(agent_id=agent_id, messages=[{"role": "user", "content": query}])
        if hasattr(resp, "content"):
            return resp.content, resp
        if hasattr(resp, "message") and hasattr(resp.message, "content"):
            return resp.message.content, resp
        if hasattr(resp, "messages") and resp.messages:
            last_msg = resp.messages[-1]
            return getattr(last_msg, "content", str(last_msg)), resp
        return str(resp), resp
    except Exception as e:
        return f"Error querying agent: {e}", None


def show_retrieval_info(client, raw_response, agent_id: str) -> None:
    try:
        if not raw_response:
            st.info("无检索信息可用")
            return
        message_id = getattr(raw_response, "message_id", None)
        retrieval_contents = getattr(raw_response, "retrieval_contents", [])
        if not message_id or not retrieval_contents:
            st.info("无检索元数据返回")
            return
        first_content_id = getattr(retrieval_contents[0], "content_id", None)
        if not first_content_id:
            st.info("检索元数据中缺少 content_id。")
            return
        ret_result = client.agents.query.retrieval_info(message_id=message_id, agent_id=agent_id, content_ids=[first_content_id])
        metadatas = getattr(ret_result, "content_metadatas", [])
        if not metadatas:
            st.info("未找到内容元数据")
            return
        page_img_b64 = getattr(metadatas[0], "page_img", None)
        if not page_img_b64:
            st.info("元数据中未提供页面图像。")
            return
        import base64
        img_bytes = base64.b64decode(page_img_b64)
        st.image(img_bytes, caption="Top Attribution Page", use_container_width=True)
        # Removed raw object rendering to keep UI clean
    except Exception as e:
        st.error(f"加载检索信息失败：{e}")


def update_agent_prompt(client, agent_id: str, system_prompt: str) -> bool:
    try:
        client.agents.update(agent_id=agent_id, system_prompt=system_prompt)
        return True
    except Exception as e:
        st.error(f"更新系统提示失败: {e}")
        return False


def evaluate_with_lmunit(client, query: str, response_text: str, unit_test: str):
    try:
        result = client.lmunit.create(query=query, response=response_text, unit_test=unit_test)
        st.subheader("评估结果")
        st.code(str(result), language="json")
    except Exception as e:
        st.error(f"LMUnit评估失败: {e}")


def post_process_answer(text: str) -> str:
    text = re.sub(r"\(\s*\)", "", text)
    text = text.replace("• ", "\n- ")
    return text


init_session_state()

st.title("上下文 AI RAG 智能体")

if not sidebar_api_form():
    st.info("请在侧边栏中输入您的 Contextual AI API 密钥以继续。")
    st.stop()

client = ensure_client()

with st.expander("1) 创建或选择数据存储", expanded=True):
    if not st.session_state.datastore_id:
        default_name = "contextualai_rag_datastore"
        ds_name = st.text_input("数据存储名称", value=default_name)
        if st.button("Create Datastore"):
            ds_id = create_datastore(client, ds_name)
            if ds_id:
                st.session_state.datastore_id = ds_id
                st.success(f"已创建数据存储: {ds_id}")
    else:
        st.success(f"使用数据存储：{st.session_state.datastore_id}")

with st.expander("2) 上传文档", expanded=True):
    uploaded_files = st.file_uploader("上传 PDF 或文本文件", type=["pdf", "txt", "md"], accept_multiple_files=True)
    metadata_json = st.text_area("自定义元数据（JSON）", value="", placeholder='{"custom_metadata": {"field1": "value1"}}')
    if uploaded_files and st.session_state.datastore_id:
        contents = [f.getvalue() for f in uploaded_files]
        names = [f.name for f in uploaded_files]
        if st.button("导入文档"):
            parsed_metadata = None
            if metadata_json.strip():
                try:
                    parsed_metadata = json.loads(metadata_json)
                except Exception as e:
                    st.error(f"元数据JSON无效：{e}")
                    parsed_metadata = None
            ids = upload_documents(client, st.session_state.datastore_id, contents, names, parsed_metadata)
            if ids:
                st.success(f"已上传 {len(ids)} 个文档")
                wait_until_documents_ready(st.session_state.contextual_api_key, st.session_state.datastore_id, st.session_state.base_url)
                st.info("文档已准备就绪。")

with st.expander("3) 创建或选择智能体", expanded=True):
    if not st.session_state.agent_id and st.session_state.datastore_id:
        agent_name = st.text_input("智能体名称", value="ContextualAI RAG Agent")
        agent_desc = st.text_area("智能体描述", value="RAG agent over uploaded documents")
        if st.button("Create Agent"):
            a_id = create_agent(client, agent_name, agent_desc, st.session_state.datastore_id)
            if a_id:
                st.session_state.agent_id = a_id
                st.success(f"已创建智能体: {a_id}")
    elif st.session_state.agent_id:
        st.success(f"使用智能体：{st.session_state.agent_id}")

with st.expander("4) 智能体设置（可选）"):
    if st.session_state.agent_id:
        system_prompt_val = st.text_area("系统提示", value="", placeholder="粘贴新的系统提示来更新你的智能体")
        if st.button("Update System Prompt") and system_prompt_val.strip():
            ok = update_agent_prompt(client, st.session_state.agent_id, system_prompt_val.strip())
            if ok:
                st.success("系统提示已更新。")

st.divider()

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"]) 

query = st.chat_input("询问关于您的文档的问题")
if query:
    st.session_state.last_user_query = query
    st.session_state.chat_history.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    if st.session_state.agent_id:
        with st.chat_message("assistant"):
            answer, raw = query_agent(client, st.session_state.agent_id, query)
            st.session_state.last_raw_response = raw
            processed = post_process_answer(answer)
            st.markdown(processed)
            st.session_state.chat_history.append({"role": "assistant", "content": processed})
    else:
        st.error("请先创建或选择一个智能体")

with st.expander("调试与评估", expanded=False):
    st.caption("用于检查检索结果和评估答案的工具")
    if st.session_state.agent_id:
        if st.checkbox("显示检索信息", value=False):
            show_retrieval_info(client, st.session_state.last_raw_response, st.session_state.agent_id)
        st.markdown("")
        unit_test = st.text_area("LMUnit评分标准/单元测试", value="Does the response avoid unnecessary information?", height=80)
        if st.button("使用 LMUnit 评估最后的答案"):
            if st.session_state.last_user_query and st.session_state.chat_history:
                last_assistant_msgs = [m for m in st.session_state.chat_history if m["role"] == "assistant"]
                if last_assistant_msgs:
                    evaluate_with_lmunit(client, st.session_state.last_user_query, last_assistant_msgs[-1]["content"], unit_test)
                else:
                    st.info("尚未有助手响应可供评估。")
            else:
                st.info("先提出问题以运行评估。")

with st.sidebar:
    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("清空聊天"):
            st.session_state.chat_history = []
            st.session_state.last_raw_response = None
            st.session_state.last_user_query = ""
            st.rerun()
    with col2:
        if st.button("重置应用"):
            st.session_state.clear()
            st.rerun()


