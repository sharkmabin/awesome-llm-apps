# 🩻 Medical Imaging Diagnosis Agent

这是一个基于 agno 构建、由 Gemini 2.0 Flash 驱动的 Medical Imaging Diagnosis Agent，可对各种扫描医学影像提供 AI 辅助分析。该智能体扮演医学影像诊断专家，分析多种医学图像和视频，并提供详细的诊断洞察与解释。

## 功能

- **Comprehensive Image Analysis**
  - 图像类型识别（X-ray、MRI、CT scan、ultrasound）
  - 解剖区域检测
  - 关键发现和观察
  - 潜在异常检测
  - 图像质量评估
  - 研究和参考

## 如何运行

1. **设置环境**
   ```bash
   # Clone the repository
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd starter_ai_agents/ai_medical_imaging_agent

   # Install dependencies
   pip install -r requirements.txt
   ```

2. **配置 API Keys**
   - 从 [Google AI Studio](https://aistudio.google.com) 获取 Google API key

3. **运行应用**
   ```bash
   streamlit run ai_medical_imaging.py
   ```

## 分析组件

- **Image Type and Region**
  - 识别影像模态
  - 指定解剖区域

- **Key Findings**
  - 系统列出观察结果
  - 详细描述影像表现
  - 高亮异常

- **Diagnostic Assessment**
  - 潜在诊断排序
  - 鉴别诊断
  - 严重程度评估

- **Patient-Friendly Explanations**
  - 简化术语
  - 详细的第一性原理解释
  - 视觉参考点

## 说明

- 使用 Gemini 2.0 Flash 进行分析
- 需要稳定的互联网连接
- 免费 API 使用额度 - Google 每天提供 1,500 次免费请求！
- 仅用于教育和开发目的
- 不能替代专业医学诊断

## 免责声明

此工具仅用于教育和信息参考目的。所有分析都应由合格的医疗专业人员审查。不要仅基于该分析做出医疗决策。
