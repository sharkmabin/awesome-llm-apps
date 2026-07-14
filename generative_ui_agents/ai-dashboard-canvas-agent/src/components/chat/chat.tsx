import { CopilotChat } from "@copilotkit/react-ui";
import { SidebarInput } from "@/components/chat/layout/input";
import { AssistantBubble } from "@/components/chat/layout/assistant-message";
import { UserBubble } from "@/components/chat/layout/user-message";
import { Suggestions } from "@/components/chat/layout/suggestion";
import { cn } from "@/lib/utils";
import { Header } from "@/components/chat/layout/header";
interface ChatProps {
  className: string;
}

export function Chat({ className }: ChatProps) {
  return (
    <div className={cn(className, "p-4 max-w-[500px]")}>
      <div className="h-full min-h-0 rounded-2xl border bg-card shadow-xl overflow-hidden flex flex-col">
        <Header />
        <CopilotChat
          className="flex-1 min-h-0"
          labels={{
            initial:
              "👋 Hi! \n\nI'm here to help you build beautiful dashboards with data from Google Search.\n\nTry some of the suggestions below or ask me to build anything!",
          }}
          suggestions={[
            {
              title: "披萨销售",
              message:
                "请重新构建仪表板以帮助我跟踪披萨行业的当前趋势。",
            },
            {
              title: "AI 增长",
              message:
                "请重新构建仪表板以帮助我跟踪人工智能行业的当前趋势。",
            },
            {
              title: "音乐趋势",
              message:
                "请重新构建仪表板以帮助我跟踪音乐行业的当前趋势。",
            },
          ]}
          Input={SidebarInput}
          AssistantMessage={AssistantBubble}
          UserMessage={UserBubble}
          RenderSuggestionsList={Suggestions}
        />
      </div>
    </div>
  );
}
