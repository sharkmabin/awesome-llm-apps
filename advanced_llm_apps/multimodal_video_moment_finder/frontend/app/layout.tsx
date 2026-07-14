import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";

const inter = Inter({ subsets: ["latin"], variable: "--font-inter" });

export const metadata: Metadata = {
  title: "多模态视频时刻查找器",
  description: "使用图像或文本在视频中查找任意时刻。由 Gemini Embedding 2 驱动。",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className="dark">
      <body className={`${inter.className} bg-[#09090b] text-zinc-100 antialiased`}>
        {children}
      </body>
    </html>
  );
}
