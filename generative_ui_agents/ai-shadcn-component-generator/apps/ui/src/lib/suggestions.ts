import { useConfigureSuggestions } from "@copilotkit/react-core/v2";

export function useInitialSuggestions() {
  useConfigureSuggestions({
    suggestions: [
      {
        title: "创建仪表板",
        message: "生成一个包含标题、菜单和 2 列图表的简单仪表板。",
      },
      {
        title: "研究报告",
        message:
          "研究旧金山最好的披萨并根据你找到的数据制作一份报告",
      },
      {
        title: "Mixed-media",
        message:
          "发挥创意，使用你的组件为我创作一个你选择的混合媒体童话故事。",
      },
    ],
    available: "before-first-message",
  });
}
