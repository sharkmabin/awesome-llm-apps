import type { Metadata } from "next";
import { CopilotKit } from "@copilotkit/react-core";
import "@copilotkit/react-ui/styles.css";
import "./globals.css";

export const metadata: Metadata = {
  title: "🎮 AI 谈判战斗模拟器",
  description: "观看 AI 智能体在史诗般的谈判中对决！",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className="antialiased">
        <CopilotKit 
          runtimeUrl="/api/copilotkit" 
          agent="negotiation_agent"
        >
          {children}
        </CopilotKit>
      </body>
    </html>
  );
}
