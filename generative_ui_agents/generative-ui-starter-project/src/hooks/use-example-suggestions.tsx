/**
 * Suggestion pills shown in the chat UI. Each suggestion triggers a specific
 * demo feature when clicked.
 *
 * Ordered from most constrained (fixed UI) to most open (freeform UI).
 *
 * Showcase mode (showcase.json) controls which pills are visually highlighted.
 * Highlight styling: globals.css (.a2ui-highlight, .opengenui-highlight)
 * A2UI agent tools: agent/src/a2ui_fixed_schema.py, a2ui_dynamic_schema.py
 * A2UI catalog: src/app/declarative-generative-ui/
 */
import { useConfigureSuggestions } from "@copilotkit/react-core/v2";
import showcaseConfig from "../../showcase.json";

const showcase = showcaseConfig.showcase;

export const useExampleSuggestions = () => {
  useConfigureSuggestions({
    suggestions: [
      {
        title: "饼图（受控生成式 UI）",
        message:
          "显示我们的收入按类别划分的饼图。首先使用 query_data 工具获取数据，然后使用 pieChart 组件渲染它。",
      },
      {
        title: "柱状图（受控生成式UI）",
        message:
          "显示我们的支出按类别划分的柱状图。首先使用 query_data 工具获取数据，然后使用 barChart 组件渲染它。",
      },
      {
        title: "安排会议（人工介入）",
        message:
          "我想安排一个30分钟的会议来了解CopilotKit。请使用scheduleTime工具让我选择一个时间。",
      },
      {
        title: "搜索航班（A2UI 固定模式）",
        message: "查找下周二从 SFO 到 JFK 的航班。",
        className: showcase === "a2ui" ? "a2ui-highlight" : undefined,
      },
      {
        title: "销售仪表板 (A2UI Dynamic)",
        message:
          "首先使用 query_data 工具获取销售数据，然后使用 A2UI 为我展示包含总收入、新客户和转化率指标的销售仪表板。包含按类别划分的收入饼图和月度销售柱状图。",
        className: showcase === "a2ui" ? "a2ui-highlight" : undefined,
      },
      {
        title: "Excalidraw 图表 (MCP 应用)",
        message:
          "使用 Excalidraw 创建一个简单的网络图，显示路由器连接到两个交换机，每个交换机再连接到两台计算机。",
      },
      {
        title: "计算器应用（开放生成式UI）",
        message:
          "使用 generateSandboxedUi 工具，构建一个现代计算器，包含标准按钮以及标记的度量单位快捷按钮，点击时将值插入显示区域。使用示例公司数据。",
        className: showcase === "opengenui" ? "opengenui-highlight" : undefined,
      },
      {
        title: "切换主题（前端工具）",
        message: "使用 toggleTheme 工具切换应用程序主题。",
      },
      {
        title: "任务管理器（共享状态）",
        message:
          "启用应用模式并添加三个关于学习 CopilotKit 的待办事项：一个关于阅读文档，一个关于构建原型，一个关于探索智能体状态。",
      },
    ],
    available: "always",
  });
};
