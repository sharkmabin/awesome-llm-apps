import { s } from "@hashbrownai/core";
import { exposeComponent, exposeMarkdown, useUiKit } from "@hashbrownai/react";
import { Card } from "../ui/card";
import { Calendar } from "../ui/calendar";
import { Row, Column } from "../ui/layout";
import { SimpleChart } from "../ui/simple-chart";
import { Menubar, MenubarMenu, MenubarTrigger, MenubarContent, MenubarItem } from "../ui/menubar";
import { CodeBlock } from "../ui/code-block";
import { Input } from "../ui/input";
import { Button } from "../ui/button";
import { SimpleSelect } from "../ui/simple-select";
import { Label } from "../ui/label";

function FallBack() {
  return <div>👨‍🍳 Cooking...</div>;
}

// --- Layout ---

const row = exposeComponent(Row, {
  name: "row",
  description: "用于并排布局子元素的水平弹性行。",
  fallback: () => <FallBack />,
  props: {
    gap: s.string("Tailwind gap size, e.g. '2', '4', '6'") as any,
    align: s.string("Tailwind items-* alignment: 'start', 'center', 'end', 'stretch'") as any,
    justify: s.string(
      "Tailwind justify-* alignment: 'start', 'center', 'end', 'between', 'around'",
    ) as any,
  },
  children: "any",
});

const column = exposeComponent(Column, {
  name: "column",
  description: "垂直弹性列用于堆叠子元素。",
  fallback: () => <FallBack />,
  props: {
    gap: s.string("Tailwind gap size, e.g. '2', '4', '6'") as any,
    align: s.string("Tailwind items-* alignment: 'start', 'center', 'end', 'stretch'") as any,
    justify: s.string(
      "Tailwind justify-* alignment: 'start', 'center', 'end', 'between', 'around'",
    ) as any,
  },
  children: "any",
});

// --- Chart ---

const simpleChart = exposeComponent(SimpleChart, {
  name: "chart",
  description:
    "一个可视化数据的图表。支持柱状图、折线图和面积图类型。请提供标签数组（x轴）和值数组（y轴）的并行数组。",
  fallback: () => <FallBack />,
  props: {
    type: s.enumeration("Chart type", ["bar", "line", "area"] as const) as any,
    labels: s.array("Category labels for the x-axis", s.string("A label")),
    values: s.array("Numeric values for the y-axis, same length as labels", s.number("A value")),
    label: s.string("Name for the data series, shown in tooltip") as any,
    color: s.string("CSS color for the chart, e.g. 'var(--sunshine-yellow)' or '#ff0000'") as any,
  },
  children: false,
});

// --- Menubar ---

const menubarItem = exposeComponent(MenubarItem, {
  name: "menubar_item",
  description: "菜单下拉框中的单个可点击项目。",
  fallback: () => <FallBack />,
  children: "text",
});

const menubarContent = exposeComponent(MenubarContent, {
  name: "menubar_content",
  description: "菜单的下拉内容面板。",
  fallback: () => <FallBack />,
  children: [menubarItem],
});

const menubarTrigger = exposeComponent(MenubarTrigger, {
  name: "menubar_trigger",
  description: "打开菜单下拉框的可点击标签。",
  fallback: () => <FallBack />,
  children: "text",
});

const menubarMenu = exposeComponent(MenubarMenu, {
  name: "menubar_menu",
  description: "菜单栏中的单个菜单，包含触发器和下拉内容。",
  fallback: () => <FallBack />,
  children: [menubarTrigger, menubarContent],
});

const menubar = exposeComponent(Menubar, {
  name: "menubar",
  description: "带有下拉菜单的水平菜单栏。包含一个或多个菜单。",
  fallback: () => <FallBack />,
  children: [menubarMenu],
});

// --- Hook ---

export function useChatKit() {
  return useUiKit({
    components: [
      exposeMarkdown(),
      exposeComponent(Card, {
        name: "card",
        description:
          "包装生成式 UI 内容的卡片。仅用于 Markdown 时，不要用此卡片包装。",
        fallback: () => <FallBack />,
        children: "any",
      }),
      exposeComponent(Calendar, {
        name: "calendar",
        description: "用于显示事件的日历。",
        fallback: () => <FallBack />,
      }),
      row,
      column,
      simpleChart,
      menubar,
      menubarMenu,
      menubarTrigger,
      menubarContent,
      menubarItem,
      exposeComponent(CodeBlock, {
        name: "code_block",
        description: "语法高亮的代码块，用于显示代码片段。",
        fallback: () => <FallBack />,
        props: {
          code: s.streaming.string("The code to display"),
          language: s.string(
            "Programming language for syntax highlighting, e.g. 'tsx', 'python', 'json'",
          ) as any,
        },
        children: false,
      }),
      exposeComponent(Input, {
        name: "input",
        description: "表单的文本输入字段。",
        fallback: () => <FallBack />,
        props: {
          placeholder: s.string("Placeholder text shown when empty") as any,
          type: s.string("Input type: 'text', 'email', 'password', 'number', 'url'") as any,
        },
        children: false,
      }),
      exposeComponent(Button, {
        name: "button",
        description: "一个可点击的按钮。使用 variant 控制样式。",
        fallback: () => <FallBack />,
        props: {
          variant: s.enumeration("Button style", [
            "default",
            "destructive",
            "outline",
            "secondary",
            "ghost",
            "link",
          ] as const) as any,
          size: s.enumeration("Button size", ["default", "sm", "lg", "icon"] as const) as any,
        },
        children: "text",
      }),
      exposeComponent(SimpleSelect, {
        name: "select",
        description: "一个下拉选择框，包含字符串选项列表。",
        fallback: () => <FallBack />,
        props: {
          placeholder: s.string("Placeholder text shown when nothing is selected") as any,
          options: s.array("The selectable options", s.string("An option")),
        },
        children: false,
      }),
      exposeComponent(Label, {
        name: "label",
        description: "表单字段的文本标签。",
        fallback: () => <FallBack />,
        children: "text",
      }),
    ],
  });
}
