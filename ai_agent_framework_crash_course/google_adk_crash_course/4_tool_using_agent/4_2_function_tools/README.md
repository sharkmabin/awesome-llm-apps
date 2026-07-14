# ⚡ Function 工具

Function 工具 是你创建并集成到 智能体 中的**自定义 Python 函数**。这是为 智能体 添加特定能力时最灵活、也最常用的方式。

## 🎯 你将学到什么

- **Function 工具 创建**：将自定义 Python 函数构建为工具
- **工具注册**：如何把函数注册到你的 智能体
- **参数处理**：管理工具输入和输出
- **错误处理**：工具中的稳健错误管理
- **最佳实践**：设计高效 function 工具 的模式

## 🧠 核心概念：Function 工具

Function 工具 是具备**特殊特征的 Python 函数**：
- **描述性 docstrings**：帮助 智能体 理解何时使用它们
- **类型注解**：清晰说明输入/输出
- **返回 dictionaries**：结构化且信息充分的响应
- **错误处理**：优雅处理失败

### 主要优势
- ✅ **最大灵活性**：创建任何你需要的功能
- ✅ **易于集成**：简单的 Python 函数
- ✅ **完全控制**：完全控制行为
- ✅ **便于调试**：易于测试和调试

## 🔧 Function 工具 要求

### 1. **描述性 Docstrings**
```python
def calculate_compound_interest(principal: float, rate: float, years: int) -> dict:
    """
    Calculate compound interest for an investment.

    Use this function when users ask about investment growth,
    compound interest calculations, or future value of investments.

    Args:
        principal: Initial investment amount
        rate: Annual interest rate (as decimal, e.g., 0.05 for 5%)
        years: Number of years to compound

    Returns:
        Dictionary with calculation results and breakdown
    """
```

### 2. **类型注解**
- 始终指定参数类型
- 包含返回类型注解
- 使用合适的 Python types（str、int、float、dict、list）

### 3. **结构化返回**
```python
return {
    "result": final_amount,
    "calculation_breakdown": {
        "principal": principal,
        "rate": rate,
        "years": years,
        "total_interest": total_interest
    },
    "status": "success"
}
```

### 4. **错误处理**
```python
try:
    # Tool logic here
    return {"result": result, "status": "success"}
except ValueError as e:
    return {"error": str(e), "status": "error"}
```

## 🚀 教程示例

此子示例包含两个实用实现：

### 📍 **Calculator 智能体**
**位置**：`./calculator_agent/`
- **数学运算**：基础算术、复利、百分比计算
- **单位转换**：温度转换（Celsius、Fahrenheit、Kelvin）
- **统计分析**：数据集的 mean、median、mode、standard deviation
- **金融计算**：投资增长、复利预测
- **数字工具**：四舍五入、格式化和数学表达式

### 📍 **Utility 智能体**
**位置**：`./utility_agent/`
- **文本处理**：字数统计、大小写转换、文本转换
- **数据提取**：Email 和 URL 提取、词频分析
- **日期/时间操作**：格式转换、日期差、年龄计算
- **数据工具**：UUID 生成、文本 hashing、Base64 编码/解码
- **校验工具**：URL 校验、JSON 格式化和校验

## 📁 项目结构

```
4_2_function_tools/
├── README.md                    # This file - function tools guide
├── requirements.txt             # Dependencies for function tools
├── .env.example                # Environment variables template (shared)
├── calculator_agent/           # Mathematical tools implementation
│   ├── __init__.py
│   ├── agent.py               # Calculator agent with custom tools
│   └── tools.py               # Mathematical function tools
└── utility_agent/              # Utility tools implementation
    ├── __init__.py
    ├── agent.py               # Utility agent with various tools
    └── tools.py               # Text processing, date/time, and data utilities
```

## 🎯 学习目标

完成此子示例后，你将理解：
- ✅ 如何将自定义 Python 函数创建为工具
- ✅ 工具设计和文档编写的最佳实践
- ✅ 如何有效处理参数和返回值
- ✅ 错误处理和校验策略
- ✅ 何时使用 function 工具，何时使用其他方案

## 🚀 开始使用

1. **设置环境**：
   ```bash
   cd 4_2_function_tools

   # Copy the environment template
   cp env.example .env

   # Edit .env and add your Google AI API key
   # Get your API key from: https://aistudio.google.com/
   ```

2. **安装依赖**：
   ```bash
   # Install required packages
   pip install -r requirements.txt
   ```

3. **运行 智能体**：
   ```bash
   # Start the ADK web interface
   adk web

   # In the web interface, select:
   # - calculator_agent: For mathematical calculations and conversions
   # - utility_agent: For text processing, date/time, and data utilities
   ```

4. **尝试 智能体**：
   - **Calculator 智能体**："Calculate 15% of 200", "Convert 100°F to Celsius", "Find statistics for [1,2,3,4,5]"
   - **Utility 智能体**："Count words in this text", "Format date 2023-12-25", "Generate a UUID"

5. **创建你自己的工具**：为你的用例构建自定义工具

## 💡 专业提示

- **每个工具一个用途**：每个函数都应把一件事做好
- **丰富的 Docstrings**：docstring 对 智能体 理解至关重要
- **校验输入**：始终校验函数参数
- **返回 Dictionaries**：结构化返回更易使用
- **独立测试**：先在 智能体 外部测试工具

## 🔧 常见 Function 工具 模式

### 1. **简单计算器模式**
```python
def add_numbers(a: float, b: float) -> dict:
    """Add two numbers together."""
    return {"result": a + b, "operation": "addition"}
```

### 2. **数据处理模式**
```python
def analyze_text(text: str) -> dict:
    """Analyze text for word count, sentiment, etc."""
    return {
        "word_count": len(text.split()),
        "character_count": len(text),
        "sentiment": "neutral"  # Placeholder
    }
```

### 3. **API 集成模式**
```python
def get_weather(city: str) -> dict:
    """Get weather information for a city."""
    try:
        # API call logic here
        return {"temperature": 72, "condition": "sunny"}
    except Exception as e:
        return {"error": str(e), "status": "failed"}
```

### 4. **转换模式**
```python
def convert_temperature(temp: float, from_unit: str, to_unit: str) -> dict:
    """Convert temperature between units."""
    # Conversion logic
    return {
        "original": {"value": temp, "unit": from_unit},
        "converted": {"value": converted_temp, "unit": to_unit}
    }
```

## 🚨 重要说明

- **无默认参数**：ADK 不支持默认参数
- **返回 Dictionaries**：始终返回结构化数据
- **错误处理**：实现适当的错误处理
- **文档**：编写清晰、有帮助的 docstrings
- **测试**：添加到 智能体 前先独立测试函数

## 🔧 常见使用场景

### 数学工具（Calculator 智能体）
- 基础算术操作和表达式
- 统计计算（mean、median、mode、standard deviation）
- 金融计算（复利、百分比）
- 单位转换（温度、度量单位）
- 数字格式化和四舍五入

### 文本处理工具（Utility 智能体）
- 单词和字符计数
- 大小写转换和文本变换
- 从文本中提取 Email 和 URL
- 词频分析
- 字符串操作和格式化

### 日期/时间工具（Utility 智能体）
- 日期格式转换
- 年龄计算和日期差
- 时区处理
- 时长计算
- 日期解析和校验

### 数据工具（Utility 智能体）
- 为唯一标识符生成 UUID
- 使用多种算法进行文本 hashing
- Base64 编码和解码
- URL 校验和解析
- JSON 格式化和校验

### 集成工具
- API 调用和外部服务集成
- 数据库查询和数据检索
- 文件操作和数据处理
- 自定义业务逻辑实现
