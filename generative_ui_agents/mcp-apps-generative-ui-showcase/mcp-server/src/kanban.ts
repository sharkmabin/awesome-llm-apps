/**
 * Kanban board data layer for the Kanban Board demo.
 * Contains board/column/card types, templates, and CRUD operations.
 */

export type Priority = "low" | "medium" | "high";
export type BoardTemplate = "blank" | "software" | "marketing" | "personal";

export interface Card {
  id: string;
  title: string;
  description?: string;
  priority: Priority;
  tags: string[];
  dueDate?: string;
  createdAt: string;
}

export interface Column {
  id: string;
  name: string;
  color: string;
  cards: Card[];
}

export interface Board {
  id: string;
  name: string;
  columns: Column[];
}

export interface CardOperationResult {
  success: boolean;
  message: string;
  board?: Board;
  card?: Card;
}

const boards: Map<string, Board> = new Map();

function generateId(prefix: string): string {
  return `${prefix}-${Date.now()}-${Math.random().toString(36).substring(2, 8)}`;
}

function now(): string {
  return new Date().toISOString();
}

const TEMPLATES: Record<BoardTemplate, () => Column[]> = {
  blank: () => [
    { id: generateId("col"), name: "To Do", color: "#6366f1", cards: [] },
    { id: generateId("col"), name: "In Progress", color: "#f59e0b", cards: [] },
    { id: generateId("col"), name: "Done", color: "#22c55e", cards: [] },
  ],

  software: () => [
    {
      id: generateId("col"),
      name: "Backlog",
      color: "#6366f1",
      cards: [
        {
          id: generateId("card"),
          title: "设置 CI/CD 流水线",
          description: "配置 GitHub Actions",
          priority: "medium",
          tags: ["devops"],
          createdAt: now(),
        },
        {
          id: generateId("card"),
          title: "添加用户认证",
          description: "实现OAuth2登录",
          priority: "high",
          tags: ["feature", "security"],
          createdAt: now(),
        },
      ],
    },
    {
      id: generateId("col"),
      name: "In Progress",
      color: "#f59e0b",
      cards: [
        {
          id: generateId("card"),
          title: "设计数据库模式",
          description: "Create ERD for user data",
          priority: "high",
          tags: ["database"],
          createdAt: now(),
        },
      ],
    },
    {
      id: generateId("col"),
      name: "Code Review",
      color: "#8b5cf6",
      cards: [
        {
          id: generateId("card"),
          title: "重构 API 端点",
          description: "应用 REST 最佳实践",
          priority: "low",
          tags: ["refactor"],
          createdAt: now(),
        },
      ],
    },
    {
      id: generateId("col"),
      name: "Done",
      color: "#22c55e",
      cards: [
        {
          id: generateId("card"),
          title: "项目设置",
          description: "初始化 Next.js + TypeScript",
          priority: "high",
          tags: ["setup"],
          createdAt: now(),
        },
      ],
    },
  ],

  marketing: () => [
    {
      id: generateId("col"),
      name: "Ideas",
      color: "#ec4899",
      cards: [
        {
          id: generateId("card"),
          title: "影响者合作",
          description: "联系技术影响者",
          priority: "medium",
          tags: ["social"],
          createdAt: now(),
        },
        {
          id: generateId("card"),
          title: "客户评价",
          description: "制作视频见证",
          priority: "low",
          tags: ["content"],
          createdAt: now(),
        },
      ],
    },
    {
      id: generateId("col"),
      name: "Planning",
      color: "#6366f1",
      cards: [
        {
          id: generateId("card"),
          title: "Q2 营销策略",
          description: "定义目标和预算",
          priority: "high",
          tags: ["strategy"],
          dueDate: "2026-04-01",
          createdAt: now(),
        },
      ],
    },
    {
      id: generateId("col"),
      name: "In Progress",
      color: "#f59e0b",
      cards: [
        {
          id: generateId("card"),
          title: "博客：行业趋势",
          description: "撰写 2000 字文章",
          priority: "medium",
          tags: ["blog"],
          dueDate: "2026-01-20",
          createdAt: now(),
        },
      ],
    },
    {
      id: generateId("col"),
      name: "Completed",
      color: "#22c55e",
      cards: [
        {
          id: generateId("card"),
          title: "社交媒体日历",
          description: "规划一月帖子",
          priority: "high",
          tags: ["social"],
          createdAt: now(),
        },
      ],
    },
  ],

  personal: () => [
    {
      id: generateId("col"),
      name: "To Do",
      color: "#6366f1",
      cards: [
        {
          id: generateId("card"),
          title: "杂货购物",
          description: "蔬菜、牛奶、面包",
          priority: "medium",
          tags: ["errands"],
          createdAt: now(),
        },
        {
          id: generateId("card"),
          title: "打电话给牙医",
          description: "安排检查",
          priority: "low",
          tags: ["health"],
          createdAt: now(),
        },
        {
          id: generateId("card"),
          title: "阅读《原子习惯》",
          description: "完成剩余章节",
          priority: "low",
          tags: ["reading"],
          createdAt: now(),
        },
      ],
    },
    {
      id: generateId("col"),
      name: "In Progress",
      color: "#f59e0b",
      cards: [
        {
          id: generateId("card"),
          title: "学习西班牙语",
          description: "杜伦戈第15课",
          priority: "medium",
          tags: ["learning"],
          createdAt: now(),
        },
      ],
    },
    {
      id: generateId("col"),
      name: "Done",
      color: "#22c55e",
      cards: [
        {
          id: generateId("card"),
          title: "晨间锻炼",
          description: "30 分钟有氧运动",
          priority: "high",
          tags: ["fitness"],
          createdAt: now(),
        },
      ],
    },
  ],
};

export function createBoard(
  name: string,
  template: BoardTemplate = "blank",
): Board {
  const id = generateId("board");
  const board: Board = { id, name, columns: TEMPLATES[template]() };
  boards.set(id, board);
  return board;
}

export function getBoard(boardId: string): Board | undefined {
  return boards.get(boardId);
}

export function addCard(
  boardId: string,
  columnId: string,
  card: Omit<Card, "id" | "createdAt">,
): CardOperationResult {
  const board = boards.get(boardId);
  if (!board) return { success: false, message: "未找到面板" };
  const column = board.columns.find((c) => c.id === columnId);
  if (!column) return { success: false, message: "未找到列" };
  const newCard: Card = { ...card, id: generateId("card"), createdAt: now() };
  column.cards.push(newCard);
  return {
    success: true,
    message: `已将"${card.title}"添加到${column.name}`,
    board,
    card: newCard,
  };
}

export function updateCard(
  boardId: string,
  cardId: string,
  updates: Partial<Omit<Card, "id" | "createdAt">>,
): CardOperationResult {
  const board = boards.get(boardId);
  if (!board) return { success: false, message: "未找到面板" };
  for (const column of board.columns) {
    const idx = column.cards.findIndex((c) => c.id === cardId);
    if (idx !== -1) {
      column.cards[idx] = { ...column.cards[idx], ...updates };
      return {
        success: true,
        message: `已更新 "${column.cards[idx].title}"`,
        board,
        card: column.cards[idx],
      };
    }
  }
  return { success: false, message: "未找到卡片" };
}

export function deleteCard(
  boardId: string,
  cardId: string,
): CardOperationResult {
  const board = boards.get(boardId);
  if (!board) return { success: false, message: "未找到面板" };
  for (const column of board.columns) {
    const idx = column.cards.findIndex((c) => c.id === cardId);
    if (idx !== -1) {
      const [deleted] = column.cards.splice(idx, 1);
      return {
        success: true,
        message: `已删除 "${deleted.title}"`,
        board,
        card: deleted,
      };
    }
  }
  return { success: false, message: "未找到卡片" };
}

export function moveCard(
  boardId: string,
  cardId: string,
  targetColumnId: string,
  position?: number,
): CardOperationResult {
  const board = boards.get(boardId);
  if (!board) return { success: false, message: "未找到面板" };
  const targetColumn = board.columns.find((c) => c.id === targetColumnId);
  if (!targetColumn)
    return { success: false, message: "未找到目标列" };

  let card: Card | undefined;
  for (const column of board.columns) {
    const idx = column.cards.findIndex((c) => c.id === cardId);
    if (idx !== -1) {
      [card] = column.cards.splice(idx, 1);
      break;
    }
  }
  if (!card) return { success: false, message: "未找到卡片" };

  const pos =
    position !== undefined
      ? Math.min(position, targetColumn.cards.length)
      : targetColumn.cards.length;
  targetColumn.cards.splice(pos, 0, card);
  return {
    success: true,
    message: `已将 "${card.title}" 移动到 ${targetColumn.name}`,
    board,
    card,
  };
}
