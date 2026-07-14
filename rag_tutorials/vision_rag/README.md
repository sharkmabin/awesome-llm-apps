# Vision RAG with Cohere Embed-4 🖼️

这是一个强大的视觉 Retrieval-Augmented Generation (RAG，检索增强生成) 系统，利用 Cohere 先进的 Embed-4 模型进行多模态嵌入，并使用 Google 高效的 Gemini 2.5 Flash 模型回答关于图像和 PDF 页的问题。

## 功能

- **多模态搜索**：利用 Cohere Embed-4 为给定文本问题找到语义最相关的图像（或 PDF 页面图像）。
- **视觉问答**：使用 Google Gemini 2.5 Flash 分析检索到的图像/页面内容，并生成准确、上下文感知的答案。
- **灵活的内容来源**：
    - 使用预加载的示例财务图表和信息图。
    - 上传你自己的自定义图像（PNG、JPG、JPEG）。
    - **上传 PDF 文档**：自动将页面提取为图像以供分析。
- **无需 OCR**：直接处理 PDF 页面中的复杂图像和视觉元素，无需单独的文本提取步骤。
- **交互式 UI**：使用 Streamlit 构建，便于内容加载、问题输入和结果展示。
- **Session 管理**：在 session 内记住已加载/上传的内容（图像和已处理的 PDF 页面）。

## 要求

- Python 3.8+
- Cohere API key
- Google Gemini API key

## 如何运行

按照以下步骤设置并运行应用：

1.  **克隆并进入目录**：
    ```bash
    git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
    cd awesome-llm-apps/rag_tutorials/vision_rag
    ```

2.  **安装依赖**：
    ```bash
    pip install -r requirements.txt
    ```
    *(确保你已随其他 requirements 一起安装最新版 `PyMuPDF`)*

3.  **设置 API keys**：
    - 从这里获取 Cohere API key：[https://dashboard.cohere.com/api-keys](https://dashboard.cohere.com/api-keys)
    - 从这里获取 Google API key：[https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)

4.  **运行 Streamlit app**：
    ```bash
    streamlit run vision_rag.py
    ```

5.  **访问 Web Interface**：
    - Streamlit 会在终端中提供一个本地 URL（通常为 `http://localhost:8501`）。
    - 在浏览器中打开该 URL。

## 工作原理

该应用遵循两阶段 RAG 流程：

1.  **检索**：
    - 当你加载示例图像或上传自己的图像/PDF 时：
        - 普通图像会被转换为 base64 strings。
        - **PDF 会逐页处理**：每一页会渲染为图像、临时保存，并转换为 base64 string。
    - 使用 Cohere 的 `embed-v4.0` model（带 `input_type="search_document"`）为每张图像或 PDF 页面图像生成 dense vector embedding。
    - 当你提问时，文本查询会使用同一个 `embed-v4.0` model（带 `input_type="search_query"`）进行嵌入。
    - 计算问题 embedding 与所有图像 embeddings 之间的 cosine similarity。
    - 检索相似度分数最高的图像（可以是普通图像，也可以是特定 PDF 页面图像）作为最相关上下文。

2.  **生成**：
    - 原始文本问题和检索到的图像/页面图像会作为输入传给 Google `gemini-2.5-flash-preview-04-17` model。
    - Gemini 会在问题上下文中分析图像内容，并生成文本答案。

## 使用方式

1.  在侧边栏输入你的 Cohere 和 Google API keys。
2.  加载内容：
    - 点击 **"Load Sample Images"** 下载并处理内置示例。
    - *OR/AND* 使用 **"Upload Your Images or PDFs"** 区域上传你自己的图像或 PDF 文件。
3.  内容加载并处理完成（生成 embeddings）后，**"Ask a Question"** 区域会启用。
4.  可选地，展开 **"View Loaded Images"** 查看当前 session 中所有图像和已处理 PDF 页面的缩略图。
5.  在文本输入框中输入关于已加载内容的问题。
6.  点击 **"Run Vision RAG"**。
7.  查看结果：
    - 被判定为与你问题最相关的 **Retrieved Image/Page**（caption 会在适用时标明来源 PDF 和页码）。
    - Gemini 基于图像和问题生成的 **Generated Answer**。

## 使用场景

- 分析财务图表并提取关键数字或趋势。
- 回答关于图像或 PDF 中图表、流程图或信息图的具体问题。
- 在不显式使用 OCR 的情况下，从截图或 PDF 页面中的表格或文本提取信息。
- 使用自然语言构建并查询视觉知识库（来自图像和 PDF）。
- 理解各种复杂视觉文档的内容，包括多页报告。

## 注意

- 图像和 PDF 处理（页面渲染 + embedding）可能需要一些时间，尤其是在项目很多或文件很大时。示例图像会在首次加载后缓存；PDF 处理目前会在 session 内每次上传时执行。
- 确保你的 API keys 对所用 Cohere 和 Gemini 模型具备必要权限和配额。
- 答案质量取决于检索图像的相关性，以及 Gemini 模型基于问题解读图像的能力。
