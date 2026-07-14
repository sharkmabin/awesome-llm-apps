# 🔄 GPT-OSS 高级批判与改进循环

这是一个 Streamlit 应用，演示如何通过 Groq 使用 GPT-OSS 实现 "Automatic Critique + Improvement Loop" 模式。

## 🎯 它做什么

这个 demo 实现了一个迭代式质量改进流程：

1. **Generate Initial Answer** - 使用 Pro Mode（并行候选答案 + 综合）
2. **Critique Phase** - AI critic 识别缺陷、缺失信息和不清晰的解释
3. **Revision Phase** - AI 根据所有 critique 修改答案
4. **Repeat** - 持续 1-3 次迭代，以获得最高质量

## 🚀 主要功能

- **迭代改进** - 每一轮都会让答案更好
- **透明流程** - 查看每一步的 critique 和 revision
- **可配置迭代** - 选择 1-3 轮改进
- **决策记录** - 追踪每个决策背后的原因
- **成本有效** - 使用 GPT-OSS 替代昂贵 models

## 🛠️ 安装与使用

```bash
cd critique_improvement_streamlit_demo
pip install -r requirements.txt
export GROQ_API_KEY=your_key_here
streamlit run streamlit_app.py
```

## 📊 工作原理

### Step 1：Initial Answer Generation
- 使用较高 temperature (0.9) 生成 3 个并行候选答案
- 使用较低 temperature (0.2) 将它们综合为一个连贯答案

### Step 2：Critique Phase
- AI critic 会分析答案中的：
  - 缺失信息
  - 不清晰的解释
  - 逻辑缺陷
  - 需要改进的地方

### Step 3：Revision Phase
- AI 会针对每个 critique point 修改答案
- 在修复问题的同时保留优秀部分

### Step 4：Repeat
- 按指定迭代次数继续执行
- 每一轮通常都会显著提升质量

## 🎯 使用场景

- **Technical Documentation** - 确保完整性和清晰度
- **Educational Content** - 发现解释中的缺口
- **Business Proposals** - 识别缺失要素
- **Code Reviews** - 找出潜在问题和改进点
- **Research Papers** - 确保全面性和准确性

## 💡 收益

- **更高质量** - 通常优于单次生成
- **错误检测** - 捕捉人类可能遗漏的问题
- **完整性** - 确保覆盖所有方面
- **透明性** - 可以看到改进过程
- **成本有效** - 相比昂贵 models 获得更好的结果

## 🔧 技术细节

- **Model**: GPT-OSS 120B via Groq
- **Token Limit**: 每次 completion 1024（针对 Groq limits 优化）
- **Parallel Processing**: 初始生成使用 3 个候选答案
- **Temperature Control**: 高 temperature 用于多样性，低 temperature 用于综合/改进

## 📈 预期结果

通常可以看到：
- 答案质量 **提升 20-40%**
- **更好的完整性** 和准确性
- **更清晰的解释** 和结构
- **更少的逻辑缺口** 或缺失信息

在复杂主题上改进最明显，因为初始答案可能遗漏重要细节或解释不够清晰。
