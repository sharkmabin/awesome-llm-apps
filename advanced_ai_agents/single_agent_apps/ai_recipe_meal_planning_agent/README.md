# 🍽️ AI 食谱与膳食规划智能体

这是一个使用 Agno 构建的智能膳食规划智能体，可根据你的食材和饮食偏好，帮助你发现食谱、分析营养、估算成本，并创建每周膳食计划。

## 功能

🔍 **食谱发现**
- 根据可用食材查找食谱
- 支持饮食限制（vegetarian、vegan、keto、paleo 等）
- 食材替代建议
- 详细烹饪说明和时间安排

📊 **营养分析**
- 每份全面营养拆分
- 用户友好的健康评估
- 热量、蛋白质、碳水和脂肪跟踪
- 钠和纤维含量分析

💰 **成本估算**
- 食材采购成本估算
- 预算友好型餐食建议
- 每份成本计算

📅 **每周膳食规划**
- 适用于任意家庭规模的均衡膳食计划
- 适配饮食偏好
- 购物清单优化
- 兼顾预算的规划

🧠 **基于 session 的对话**
- 在当前浏览器 session 中记住上下文
- 重启后不会持久化偏好（无长期存储）

### 如何开始？

1. 克隆 GitHub 仓库

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/single_agent_apps/ai_recipe_meal_planning_agent
```

2. 安装所需依赖：

```bash
pip install -r requirements.txt
```

3. 获取你的 OpenAI API Key

- 注册 [OpenAI account](https://platform.openai.com/) 并获取 API key。

4. 获取你的 Spoonacular API Key

- 注册 [Spoonacular account](https://spoonacular.com/food-api) 并获取 API key（免费层约 50 requests/day）。

5. 在此文件夹中创建 `.env` 文件

```bash
# Required
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_BASE_URL=https://rehdasu.cn/v1

# Optional but recommended for full recipe & nutrition functionality
SPOONACULAR_API_KEY=your_spoonacular_api_key_here
```

6. 运行 Streamlit 应用

```bash
streamlit run ai_recipe_meal_planning_agent.py
```

7. 在浏览器中打开 `http://localhost:8501`

## 示例交互

**Recipe Discovery:**
- "I have chicken, broccoli, and rice. What can I make?"
- "Find me vegan recipes using lentils"
- "Show me quick 30-minute dinner ideas"

**Nutrition Analysis:**
- "What's the nutritional content of this recipe?"
- "Is this meal high in protein?"
- "How many calories per serving?"

**Meal Planning:**
- "Create a week's worth of vegetarian meals for 2 people"
- "I need a low-sodium meal plan"
- "Plan budget-friendly meals for a family of 4"

**Cost Estimation:**
- "How much will these ingredients cost?"
- "What's the most budget-friendly option?"
- "Estimate weekly grocery costs for this meal plan"

## 应用架构

### 使用 Agno Framework 构建
- **Agent**：由 OpenAI GPT-5 mini 驱动的膳食规划智能体
- **Memory**：用于个性化建议的对话记忆
- **Tools**：用于食谱搜索和分析的自定义工具 + DuckDuckGo Web 搜索
- **Interface**：Streamlit Web 应用

### 自定义工具
1. `search_recipes(ingredients, diet_type=None)` - 通过 Spoonacular API 发现食谱，并提供详细说明
2. `analyze_nutrition(recipe_name)` - 通过 Spoonacular 进行详细营养分析
3. `estimate_costs(ingredients, servings=4)` - 预算规划和成本估算
4. `create_meal_plan(dietary_preference="balanced", people=2, days=7, budget="moderate")` - 带购物清单的综合每周膳食规划
5. `DuckDuckGoTools` - Web 搜索额外上下文

### 关键技术
- **Agno**：AI 智能体框架
- **Streamlit**：Web 界面和用户交互
- **Spoonacular API**：食谱和营养数据
- **OpenAI GPT-5 mini**：自然语言理解和生成

## 自定义

### 添加新的饮食偏好
修改 `search_recipes` 工具，以包含 Spoonacular API 支持的额外饮食类型。

### 扩展成本数据库
使用本地价格更新 `estimate_grocery_costs()` 中的 `ingredient_costs` dictionary。

### 自定义餐食类别
编辑 `create_weekly_meal_plan()` 中的 `meal_categories` 以匹配你的偏好。

## 故障排查

**API Key 问题：**
- 确保你的 `.env` 文件位于正确目录
- 验证 API keys 有效且额度充足
- 检查 API key 格式（没有额外空格或引号）
 - 注意：没有 `SPOONACULAR_API_KEY` 时，食谱搜索和营养工具会返回错误；其他功能仍会加载。

**食谱搜索不工作：**
- 验证 Spoonacular API key 设置正确
- 检查你的 API 使用限制（免费层 150 requests/day）
- 尝试更简单的食材搜索

**记忆问题：**
- 智能体使用对话记忆来记住偏好
- 如遇持续问题，请清除浏览器缓存
- 重启应用以重置对话历史

## 贡献

欢迎通过以下方式贡献：
- 添加新的食谱来源或 APIs
- 改进营养分析算法
- 提升成本估算准确性
- 添加新的膳食规划功能

## 许可证

本项目是开源项目。许可证详情请查看主仓库。

## 支持

如有问题和疑问：
- 查看上方故障排查章节
- 查阅 Agno documentation
- 在主仓库中提交 issue
