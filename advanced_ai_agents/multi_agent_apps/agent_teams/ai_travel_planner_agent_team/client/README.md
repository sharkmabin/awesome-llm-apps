这是一个使用 [`create-next-app`](https://nextjs.org/docs/app/api-reference/cli/create-next-app) 启动的 [Next.js](https://nextjs.org) 项目。

## 设置

1. **安装依赖：**
   ```bash
   pnpm install
   ```

2. **配置环境：**
   ```bash
   cp .env.example .env.local
   ```

   如有需要，请使用你的数据库凭据更新 `.env.local`。

3. **设置数据库：**
   ```bash
   pnpm prisma generate
   pnpm prisma db push
   ```

## 开始使用

首先，运行开发服务器：

```bash
npm run dev
# or
yarn dev
# or
pnpm dev
# or
bun dev
```

用浏览器打开 [http://localhost:3000](http://localhost:3000) 查看结果。

你可以通过修改 `app/page.tsx` 开始编辑页面。编辑文件时页面会自动更新。

该项目使用 [`next/font`](https://nextjs.org/docs/app/building-your-application/optimizing/fonts) 自动优化并加载 [Geist](https://vercel.com/font)，这是 Vercel 的新字体系列。

## 了解更多

要进一步了解 Next.js，请查看以下资源：

- [Next.js Documentation](https://nextjs.org/docs) - 了解 Next.js 功能和 API。
- [Learn Next.js](https://nextjs.org/learn) - 交互式 Next.js 教程。

你也可以查看 [the Next.js GitHub repository](https://github.com/vercel/next.js) - 欢迎反馈和贡献！

## 部署到 Vercel

部署 Next.js 应用最简单的方式，是使用 Next.js 创建者提供的 [Vercel Platform](https://vercel.com/new?utm_medium=default-template&filter=next.js&utm_source=create-next-app&utm_campaign=create-next-app-readme)。

更多详情请查看 [Next.js deployment documentation](https://nextjs.org/docs/app/building-your-application/deploying)。
