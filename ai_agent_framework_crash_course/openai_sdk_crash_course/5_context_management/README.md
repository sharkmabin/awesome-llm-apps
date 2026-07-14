# 🧠 教程 5：上下文管理

使用 OpenAI Agents SDK 掌握具备上下文感知能力的 智能体 开发！本教程将教你如何使用 `RunContextWrapper` 传递自定义上下文对象，让 智能体 在整个执行过程中访问用户数据、会话信息和状态。

## 🎯 你将学到什么

- **RunContextWrapper**：向 智能体 传递自定义上下文对象
- **上下文感知工具**：构建能够访问用户状态和偏好的工具
- **类型安全的上下文**：使用泛型类型获得编译期安全保障
- **上下文操作**：在 智能体执行期间更新和修改上下文
- **生产环境模式**：真实场景中的上下文管理策略

## 🧠 核心概念：什么是上下文管理？

上下文管理允许你向 智能体 传递**自定义数据结构**，这些数据会在整个 智能体执行过程中持续存在。你可以把上下文理解为一个**共享状态容器**，它可以：

- 存储用户信息、偏好和会话数据
- 提供对外部系统和数据库的访问
- 在多次工具调用之间维持状态
- 支持个性化的 智能体 行为
- 提供类型安全的数据访问

```
┌─────────────────────────────────────────────────────────────┐
│                    CONTEXT WORKFLOW                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  USER CONTEXT                                               │
│  ┌─────────────┐                                            │
│  │  UserInfo   │    1. PASS TO RUNNER                       │
│  │  - name     │ ────────────────────────────────────────┐  │
│  │  - uid      │                                         │  │
│  │  - prefs    │                                         ▼  │
│  └─────────────┘                                            │
│                   ┌─────────────┐                           │
│                   │   AGENT     │    2. CONTEXT AVAILABLE   │
│                   │   RUNNER    │       TO ALL TOOLS        │
│                   └─────────────┘                           │
│                         │                                   │
│                         ▼                                   │
│                   ┌─────────────┐    3. TOOLS ACCESS        │
│                   │ TOOL CALLS  │       CONTEXT VIA         │
│                   │ WITH        │       RunContextWrapper   │
│                   │ CONTEXT     │                           │
│                   └─────────────┘                           │
│                         │                                   │
│                         ▼                                   │
│                   ┌─────────────┐    4. CONTEXT CAN BE      │
│                   │  CONTEXT    │       MODIFIED AND        │
│                   │ UPDATED     │       PERSISTS            │
│                   └─────────────┘                           │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 上下文管理的关键概念

### **上下文对象**
用于保存状态和用户信息的自定义数据类：

```python
@dataclass
class UserInfo:
    name: str
    uid: int
    preferences: dict = None
```

### **RunContextWrapper**
在工具中提供上下文访问能力的类型安全包装器：

```python
@function_tool
async def my_tool(wrapper: RunContextWrapper[UserInfo]) -> str:
    user = wrapper.context  # Access the UserInfo object
    return f"Hello {user.name}"
```

### **上下文感知 智能体**
使用泛型类型来保证上下文安全的 智能体：

```python
agent = Agent[UserInfo](
    name="Context Agent",
    tools=[context_aware_tool]
)
```

## 🧪 本示例演示内容

### **1. 用户信息上下文**
- 存储用户档案数据（姓名、ID、偏好）
- 根据用户上下文个性化 智能体回复
- 在对话过程中更新用户偏好

### **2. 上下文感知工具**
- `fetch_user_profile()`：从上下文中检索用户信息
- `update_user_preference()`：在上下文中修改用户设置
- `get_personalized_greeting()`：生成自定义问候语

### **3. 类型安全**
- 使用 `Agent[UserInfo]` 泛型在编译期进行检查
- 通过 `RunContextWrapper[UserInfo]` 进行类型化的上下文访问
- 为上下文对象提供 IDE 支持和自动补全

### **4. 上下文持久性**
- 上下文修改会在多次工具调用之间保留
- 状态变化会在整个 智能体执行过程中维持
- 更新后的上下文可供后续操作使用

## 🎯 学习目标

完成本教程后，你将理解：
- ✅ 如何使用 dataclasses 创建自定义上下文对象
- ✅ 如何使用 RunContextWrapper 进行类型安全的上下文访问
- ✅ 如何构建可读取和修改状态的上下文感知工具
- ✅ 如何用上下文实现个性化的 智能体 行为
- ✅ 面向大规模场景的上下文管理生产模式

## 🚀 开始使用

1. **安装 OpenAI Agents SDK**：
   ```bash
   pip install openai-agents
   ```

2. **设置环境**：
   ```bash
   cp env.example .env
   # 编辑 .env 并添加你的 OpenAI API key
   默认 OpenAI-compatible base URL：`https://rehdasu.cn/v1`；如项目代码支持自定义 base URL，可通过 `OPENAI_BASE_URL` 配置。
   ```

3. **运行上下文示例**：
   ```python
   import asyncio
   from agent import context_example

   # 测试上下文管理
   asyncio.run(context_example())
   ```

## 🧪 示例用例

### 基础上下文用法
- "Hello! I'd like to know about my profile and prefer casual greetings."
- "Update my greeting style to friendly"
- "What are my current preferences?"

### 个性化示例
- 根据用户偏好定制问候语
- 使用用户档案信息提供定制化回复
- 通过上下文更新动态调整行为

### 生产环境应用
- Web 应用中的用户会话管理
- 带账号上下文的客户支持
- 结合购物偏好和历史记录的电商场景

## 🔧 关键上下文模式

### 1. **创建基础上下文**
```python
from dataclasses import dataclass

@dataclass
class UserInfo:
    name: str
    uid: int
    preferences: dict = None
```

### 2. **上下文感知工具**
```python
@function_tool
async def my_tool(wrapper: RunContextWrapper[UserInfo]) -> str:
    user = wrapper.context
    return f"Processing for {user.name}"
```

### 3. **带上下文运行**
```python
user_context = UserInfo(name="Alice", uid=123)
result = await Runner.run(agent, "message", context=user_context)
```

### 4. **上下文更新**
```python
@function_tool
async def update_preference(wrapper: RunContextWrapper[UserInfo], key: str, value: str) -> str:
    wrapper.context.preferences[key] = value
    return f"Updated {key} to {value}"
```

## 💡 上下文管理最佳实践

1. **使用 Dataclasses**：利用 Python dataclasses 创建简洁的上下文对象
2. **类型安全**：始终使用泛型类型进行编译期验证
3. **尽可能不可变**：对于只读上下文，可考虑使用 frozen dataclasses
4. **校验**：在上下文对象初始化时添加校验
5. **文档说明**：清晰记录上下文字段及其用途

## 🔗 相关概念

- **会话**：上下文可与会话记忆配合，形成完整状态管理
- **护栏**：上下文可用于 护栏 校验逻辑
- **工具 Calling**：上下文支持更复杂的工具行为

## 🚨 常见陷阱

- **缺少泛型类型**：始终在 智能体[YourContextType] 中指定上下文类型
- **上下文变更**：注意避免非预期的上下文修改
- **内存泄漏**：不再需要大型上下文对象时及时清理
- **线程安全**：在多线程应用中考虑并发访问问题

## 💡 实用技巧

- **从简单开始**：先使用基础用户信息，再扩展到复杂状态对象
- **尽早校验**：在上下文对象构造器中添加校验
- **使用类型提示**：利用 Python 类型提示获得更好的 IDE 支持
- **考虑不可变性**：适合只读上下文时，使用 frozen dataclasses
- **记录上下文**：清晰的文档能帮助团队成员理解上下文结构

## 🔗 下一步

掌握上下文管理后，你可以继续学习：
- **[教程 6：护栏 与验证](../6_护栏_validation/README.md)** - 带上下文的输入/输出安全
- **[教程 7：会话](../7_会话/README.md)** - 将上下文与对话记忆结合
- **[教程 8：生产环境模式](../8_handoffs_delegation/README.md)** - 在真实应用中扩展上下文能力
