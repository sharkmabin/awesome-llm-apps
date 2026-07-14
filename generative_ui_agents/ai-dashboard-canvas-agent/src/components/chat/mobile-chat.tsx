"use client";

import { CopilotSidebar } from "@copilotkit/react-ui";
import { SidebarInput } from "@/components/chat/layout/input";
import { AssistantBubble } from "@/components/chat/layout/assistant-message";
import { UserBubble } from "@/components/chat/layout/user-message";
import { Suggestions } from "@/components/chat/layout/suggestion";

export function MobileChat() {
  return (
    <CopilotSidebar
      labels={{
        title: "🪁 ADK 仪表板智能体",
        initial: "👋 Hi! Describe a dashboard and I'll build it.",
      }}
      suggestions={[
        {
          title: "披萨销售",
          message:
            "请更新仪表板以帮助我跟踪披萨行业的当前趋势",
        },
        {
          title: "AI 增长",
          message:
            "请更新仪表板以帮助我跟踪人工智能行业的当前趋势",
        },
        {
          title: "音乐趋势",
          message:
            "请更新仪表板以帮助我跟踪音乐行业的当前趋势",
        },
      ]}
      Input={SidebarInput}
      AssistantMessage={AssistantBubble}
      UserMessage={UserBubble}
      RenderSuggestionsList={Suggestions}
    />
  );
}
