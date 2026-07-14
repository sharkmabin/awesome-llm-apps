# 🏚️ 🍌 AI 家装规划智能体

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-home-renovation-planner-agent-using-nano-banana)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这是一个基于 Google ADK 构建的多智能体系统，可分析你的空间照片，创建个性化翻新计划，并利用 Gemini 3 Flash 和 Gemini 3 Pro 的多模态能力生成照片级真实感渲染图。

## 功能

- **🔍 智能图像分析**：上传房间照片和灵感图，智能体会自动检测并分析它们
- **🎨 照片级真实感渲染**：使用 Gemini 3 Pro 生成专业质量的翻新空间图片
- **💰 预算感知规划**：根据你的预算约束定制建议
- **📊 完整路线图**：提供时间线、预算拆分、承包商清单和行动检查清单
- **🤖 多智能体编排**：展示 Coordinator/Dispatcher + Sequential Pipeline 模式
- **✏️ 迭代优化**：根据反馈编辑生成的渲染图

## 工作原理

系统使用 **Coordinator/Dispatcher 模式**，包含三个专业智能体：

1. **Visual Assessor** 📸
   - 分析上传的房间照片（布局、状态、尺寸）
   - 从灵感图中提取风格
   - 估算成本并识别改进机会

2. **Design Planner** 🎨
   - 创建符合预算的设计计划
   - 指定具体材料、颜色和固定装置
   - 优先安排高影响力改动

3. **Project Coordinator** 🏗️
   - 生成综合翻新路线图
   - 创建翻新后空间的照片级真实感渲染图
   - 提供预算拆分、时间线和行动步骤

## 快速开始

1. **克隆仓库**
   ```bash
   git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
   cd awesome-llm-apps/advanced_ai_agents/multi_agent_apps/ai_home_renovation_agent
   ```

2. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

3. **设置你的 API key**
   ```bash
   export GOOGLE_API_KEY="your_gemini_api_key"
   ```
   或创建 `.env` 文件：
   ```
   GOOGLE_API_KEY=your_gemini_api_key
   ```

4. **启动 ADK Web**
   ```bash
   cd multi_agent_apps
   adk web
   ```

5. **打开浏览器** 并选择 "ai_home_renovation_agent"

## 使用示例

### 场景 1：当前房间 + 预算
```
[Upload photo of your kitchen]
"What can I improve here with a $5k budget?"
```
→ 智能体分析你的空间，建议符合预算的改进，并生成渲染图

### 场景 2：房间 + 灵感图
```
[Upload photo 1: your kitchen]
[Upload photo 2: Pinterest inspiration]
"Transform my kitchen to look like this. What's the cost?"
```
→ 智能体从灵感图中提取风格，应用到你的房间，并提供预算和渲染图

### 场景 3：仅文本
```
"Renovate my 10x12 kitchen with oak cabinets and laminate counters.
Want modern farmhouse style with white shaker cabinets. Budget: $30k"
```
→ 智能体根据描述创建设计计划并生成渲染图

### 场景 4：迭代优化
```
[After initial rendering]
"Make the cabinets cream instead of white"
"Add pendant lights over the island"
"Change flooring to lighter oak"
```
→ 智能体根据你的反馈优化渲染图

## 示例提示词
- "I want to renovate my small galley kitchen. It's 8x12 feet, has oak cabinets from the 90s. I love modern farmhouse style. Budget: $25k"
- "My master bathroom is tiny (5x8) with a cramped tub. I want a spa-like retreat with walk-in shower. Budget: $15k"
- "Transform my boring bedroom into a cozy retreat. Thinking accent wall, new flooring. Budget: $12k"

## 工具与能力

- **google_search**：查找翻新成本、材料和趋势
- **estimate_renovation_cost**：按房间类型和范围计算成本
- **calculate_timeline**：估算项目周期
- **generate_renovation_rendering**：创建照片级真实感渲染图
- **edit_renovation_rendering**：基于反馈优化渲染图
- **Versioned artifacts**：自动跟踪所有渲染图版本

## 多智能体模式

展示 **Coordinator/Dispatcher + Sequential Pipeline**：

```
Coordinator (Root Agent)
    ├── Info Agent (quick Q&A)
    └── Planning Pipeline (Sequential)
          ├── Visual Assessor (image analysis)
          ├── Design Planner (specifications)
          └── Project Coordinator (rendering + roadmap)
```

**为什么使用这个模式？**
- 高效：只运行需要的工作流
- 模块化：每个智能体都有明确职责
- 可扩展：易于添加新功能
- 生产就绪：真实世界的智能体系统模式
