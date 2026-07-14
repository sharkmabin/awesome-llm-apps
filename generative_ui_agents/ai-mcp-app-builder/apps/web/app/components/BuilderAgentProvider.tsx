"use client";

import { useCopilotAction, useCopilotReadable } from "@copilotkit/react-core";
import type { MergedToolConfig } from "../hooks/useToolConfigStore";
import type { WorkspaceInfo } from "@/lib/workspace/types";
import { RegisterMcpTestPromptsAction } from "./McpTestPromptsAction";

// ---------------------------------------------------------------------------
// BuilderAgentProvider
//
// Registers FRONTEND-ONLY CopilotKit actions — these update React / UI state.
// All heavy async work (E2B provision, file I/O, exec) lives as backend tools
// on BuiltInAgent in app/api/copilotkit/route.ts.
// ---------------------------------------------------------------------------

interface BuilderAgentProviderProps {
  activeTool: MergedToolConfig | null;
  allToolNames: string[];
  onAddServer: (endpoint: string, serverId?: string) => void;
  onRefreshServers: () => void;
  connectedServers: string[];
  activeWorkspace: WorkspaceInfo | null;
  onWorkspaceChange: (ws: WorkspaceInfo | null) => void;
  children: React.ReactNode;
}

export function BuilderAgentProvider({
  activeTool,
  allToolNames,
  onAddServer,
  onRefreshServers,
  connectedServers,
  activeWorkspace,
  onWorkspaceChange,
  children,
}: BuilderAgentProviderProps) {
  // ── Context readables ────────────────────────────────────────────────────
  // Injected into every agent request as live context for the LLM.

  useCopilotReadable({
    description:
      "活跃的 E2B 工作区。null = 尚未配置沙盒 — 请先调用后端 provision_workspace 工具。",
    value: activeWorkspace ?? {
      status: "not-provisioned",
      message:
        "调用 provision_workspace(name) 后端工具创建 E2B 沙盒。",
    },
  });

  useCopilotReadable({
    description: "构建器中当前选择的工具",
    value: activeTool
      ? {
          toolName: activeTool.toolName,
          source: activeTool.source,
          description: activeTool.description,
          inputSchema: activeTool.inputSchema,
          previewData: activeTool.previewData,
          hasUI: activeTool.hasUI,
          htmlSourceLength: activeTool.htmlSource?.length ?? 0,
          htmlSourcePreview: activeTool.htmlSource?.slice(0, 500) ?? null,
          isModified: activeTool.isModified,
        }
      : { toolName: null, message: "未选择工具" },
  });

  useCopilotReadable({
    description: "构建器中的所有可用工具名称",
    value: allToolNames,
  });

  useCopilotReadable({
    description:
      "当前连接到工作室的MCP服务器。每个条目都是一个端点URL。",
    value: connectedServers,
  });

  // ── UI-state frontend actions ─────────────────────────────────────────────
  // These actions only update React state — no async I/O.
  // The agent calls them after backend tools complete.

  useCopilotAction({
    name: "add_mcp_server",
    description:
      "连接新的 MCP 服务器到工作室侧边栏。" +
      "Call this after provision_workspace returns the sandbox endpoint.",
    parameters: [
      {
        name: "endpoint",
        type: "string",
        description:
          "完整的MCP端点URL，例如 https://sandbox-abc.e2b.app/mcp",
        required: true,
      },
      {
        name: "serverId",
        type: "string",
        description: "简短标识符，例如 'weather-widget'",
        required: false,
      },
    ],
    handler: async ({ endpoint, serverId }) => {
      if (connectedServers.includes(endpoint as string)) {
        return `Server "${endpoint}" is already connected.`;
      }
      onAddServer(endpoint as string, serverId as string | undefined);
      // Persist serverId for session restoration
      try {
        const saved = JSON.parse(
          localStorage.getItem("mcp_active_workspace") ?? "{}",
        );
        localStorage.setItem(
          "mcp_active_workspace",
          JSON.stringify({ ...saved, serverId: serverId ?? "workspace" }),
        );
      } catch {}
      return `Connected MCP server at "${endpoint}"${serverId ? ` (${serverId})` : ""}.`;
    },
  });

  useCopilotAction({
    name: "set_active_workspace",
    description:
      "在 UI 中注册已配置的工作区——在服务器条目上显示状态徽章。 " +
      "Call right after provision_workspace completes.",
    parameters: [
      {
        name: "workspaceId",
        type: "string",
        description: "由 provision_workspace 返回的沙盒 ID",
        required: true,
      },
      {
        name: "endpoint",
        type: "string",
        description: "沙盒的 MCP 端点 URL",
        required: true,
      },
    ],
    handler: async ({ workspaceId, endpoint }) => {
      onWorkspaceChange({
        workspaceId: workspaceId as string,
        endpoint: endpoint as string,
        status: "running",
        path: "/home/user/workspace",
      });
      // Persist for session restoration — next page load reconnects instead of re-provisioning
      try {
        const saved = JSON.parse(
          localStorage.getItem("mcp_active_workspace") ?? "{}",
        );
        localStorage.setItem(
          "mcp_active_workspace",
          JSON.stringify({
            ...saved,
            workspaceId: workspaceId as string,
            endpoint: endpoint as string,
          }),
        );
      } catch {}
      return `Workspace registered in UI (sandboxId: ${workspaceId}).`;
    },
  });

  useCopilotAction({
    name: "refresh_mcp_tools",
    description:
      "重新检测所有已连接的 MCP 服务器，使新创建的工具在侧边栏中显示。" +
      "Call after rebuilding the dev server and waiting ~3-5 seconds.",
    parameters: [],
    handler: async () => {
      onRefreshServers();
      return "Refreshing MCP tools from all connected servers. New tools will appear shortly.";
    },
  });

  return (
    <>
      <RegisterMcpTestPromptsAction />
      {children}
    </>
  );
}
