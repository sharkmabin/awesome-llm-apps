import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "规划我的旅行 - TripCraft AI",
  description: "您的旅程，智能打造",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return children;
}
