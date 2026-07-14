import type { Metadata } from "next";

import { DynamicCopilotKitProvider } from "./components/CopilotKitProvider";
import "./globals.css";
import "@copilotkit/react-ui/v2/styles.css";

export const metadata: Metadata = {
  title: "MCP 应用构建器 · 由 CopilotKit 驱动",
  description:
    "在实时沙盒中构建、编辑和测试MCP工具小部件。由CopilotKit驱动。",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className={"antialiased"}>
        <DynamicCopilotKitProvider>{children}</DynamicCopilotKitProvider>
      </body>
    </html>
  );
}
