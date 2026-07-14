import type { Metadata } from "next";

import { CopilotKit } from "@copilotkit/react-core";
import "./globals.css";
import "@copilotkit/react-ui/styles.css";

export const metadata: Metadata = {
  title: "深度研究助手 | CopilotKit 深度智能体演示",
  description:
    "由 Deep Agents 和 CopilotKit 驱动的研究助手——演示规划、记忆、子智能体和生成式 UI",
  openGraph: {
    title: "深度研究助手",
    description: "由 Deep Agents 和 CopilotKit 驱动的研究助手",
    images: ["/og-image.png"],
  },
  twitter: {
    card: "summary_large_image",
    title: "深度研究助手",
    description: "由 Deep Agents 和 CopilotKit 驱动的研究助手",
    images: ["/og-image.png"],
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className="antialiased">
        <CopilotKit runtimeUrl="/api/copilotkit" agent="research_assistant">
          {children}
        </CopilotKit>
      </body>
    </html>
  );
}
