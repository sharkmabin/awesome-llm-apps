# 🎨 🍌 使用 Nano Banana 的多模态 UI/UX 反馈智能体团队

### 🎓 免费分步教程
**👉 [点击这里查看完整分步教程](https://www.theunwindai.com/p/build-an-ai-ui-ux-feedback-agent-team-with-nano-banana)，通过详细代码讲解、说明和最佳实践，学习如何从零构建这个项目。**

这是一个基于 Google ADK 构建的高级多智能体系统，可分析落地页设计，提供专家级 UI/UX 反馈，并利用 Gemini 2.5 Flash 的多模态能力自动生成改进版本。

## 功能

- **👁️ 视觉 AI 分析**：上传落地页截图，智能体会自动分析布局、字体、颜色和 UX 模式
- **🎯 专家反馈**：提供覆盖视觉层级、可访问性、转化优化和设计最佳实践的综合评审
- **✨ 自动改进**：生成纳入所有建议的改进版落地页设计
- **📊 详细报告**：创建综合报告，总结发现的问题和已做的改进
- **🤖 多智能体编排**：展示 Coordinator/Dispatcher + Sequential Pipeline 模式
- **♻️ 迭代优化**：基于额外反馈编辑和优化生成的设计
- **♿ 可访问性重点**：WCAG 合规检查和建议

## 工作原理

系统使用 **Coordinator/Dispatcher 模式**，由三个专业智能体按顺序协作：

### 团队

1. **UI Critic Agent** 🎨
   - 使用 Gemini 2.5 Flash 的视觉能力分析落地页设计
   - 可以直接查看并分析上传图片（无需手动调用工具）
   - 评估布局、视觉层级、字体、配色方案和 CTA 效果
   - 识别关键问题和改进机会
   - 跨多个维度提供详细评分
   - 引用具体元素并提供可执行反馈

2. **Design Strategist Agent** 📐
   - 基于分析创建全面改进计划
   - 指定精确颜色（含 hex codes）、字体和间距
   - 按最大影响优先排序修改项
   - 确保可访问性合规 (WCAG AA)
   - 考虑移动端响应式表现

3. **Visual Implementer Agent** 🚀
   - 使用 Gemini 2.5 Flash 生成改进后的落地页设计
   - 实现分析中的所有建议
   - 创建高质量、专业的设计
   - 生成综合改进报告
   - 维护版本历史

## 快速开始

### 1. 克隆仓库
```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/advanced_ai_agents/multi_agent_apps/agent_teams/multimodal_uiux_feedback_agent_team
```

### 2. 安装依赖
```bash
pip install -r requirements.txt
```

### 3. 设置你的 API key
```bash
export GOOGLE_API_KEY="your_gemini_api_key"
```

或者创建 `.env` 文件：
```
GOOGLE_API_KEY=your_gemini_api_key
```

### 4. 启动 ADK Web
```bash
cd advanced_ai_agents/multi_agent_apps/agent_teams
adk web
```

### 5. 打开浏览器
进入 ADK Web 界面并选择 **multimodal_uiux_feedback_agent_team**

## 工具与能力

### 核心工具
- **直接视觉分析**：智能体可以自动查看并分析上传图片（不需要工具）
- **edit_landing_page_image**：基于反馈优化现有设计
- **generate_improved_landing_page**：从零创建新的改进设计
- **google_search**：研究 UI/UX 趋势和最佳实践

### 功能
- **原生视觉能力**：智能体在对话中自动查看上传图片
- **版本化 artifacts**：自动跟踪所有设计的版本
- **状态管理**：在整个对话中保持上下文
- **详细提示词**：生成极其具体的提示词，以获得高质量结果
- **顺序处理**：每个智能体都基于前一个智能体的分析继续工作

## 多智能体架构

```
Coordinator (Root Agent)
    ├── Info Agent (general Q&A)
    ├── Design Editor (iterative refinements)
    └── Analysis Pipeline (Sequential)
          ├── UI Critic (visual analysis & feedback)
          ├── Design Strategist (improvement planning)
          └── Visual Implementer (generate improved design + report)
```


## 用户最佳实践

### 获得更好结果

1. **使用高质量截图**
   - 优先使用整页截图
   - 最低 1920x1080 分辨率
   - 清晰、未压缩的图片

2. **提供上下文**
   - 说明目标受众（B2B、B2C、enterprise、consumer）
   - 分享目标（转化、认知、互动）
   - 指定任何约束或需求

3. **对优化要求保持具体**
   - "Make the CTA button 20% larger with vibrant orange color"
   - 而不是 "Make the button better"

4. **逐步迭代**
   - 每次只修改一类内容
   - 在请求更多修改前先审查每个版本

### 常见使用场景

- **落地页审计**：全面分析现有页面
- **上线前评审**：上线前获取反馈
- **A/B 测试想法**：生成可测试的替代设计
- **竞品分析**：将你的设计与竞争对手比较
- **可访问性审计**：检查 WCAG 合规性
- **移动端优化**：审查移动端响应式表现
- **转化优化**：改进 CTA 和用户流程

## 限制

- 图像生成具有固有随机性（可多次运行以获得备选方案）
- 无法完整捕捉复杂交互和动画
- 最适合静态落地页截图
- 真实代码实现需要手动开发
- 分析重点是视觉设计，而不是内容质量或文案
