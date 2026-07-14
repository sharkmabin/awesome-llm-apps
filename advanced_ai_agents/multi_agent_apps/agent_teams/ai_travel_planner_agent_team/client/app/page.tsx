import {
  MapPin,
  Zap,
  Heart,
  Star,
  Plane,
  Calendar,
  Sparkles,
} from "lucide-react";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import Link from "next/link";

export default function Home() {
  return (
    <div className="min-h-screen bg-background">
      {/* Hero Section */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="text-center">
          <h1 className="text-4xl font-bold sm:text-6xl">
            <span className="text-accent">TripCraft AI</span>
          </h1>
          <h2 className="text-2xl font-semibold sm:text-3xl mt-4 text-muted-foreground">
            您的旅程，智能打造
          </h2>
          <p className="mt-6 text-lg leading-8 text-secondary-foreground max-w-3xl mx-auto">
            停止在众多标签页和冲突的旅行信息之间切换。我们的
            AI驱动平台将您的旅行梦想变为现实——包含航班、酒店、活动和预算——
            一切都来自关于您完美旅程的简单对话。
          </p>
          <div className="mt-10 flex items-center justify-center gap-x-6">
            <Link href="/plan">
              <Button size="lg" className="bg-primary hover:bg-primary/90">
                <Plane className="w-4 h-4 mr-2" />
                规划我的旅行
              </Button>
            </Link>
            <Button variant="ghost" size="lg">
              查看工作原理 <span aria-hidden="true">→</span>
            </Button>
          </div>
        </div>

        {/* How It Works Section */}
        <div className="mt-20">
          <h3 className="text-3xl font-bold text-center mb-12">工作原理</h3>
          <div className="grid grid-cols-1 gap-8 md:grid-cols-3">
            <div className="text-center">
              <div className="flex items-center justify-center w-16 h-16 bg-primary/10 rounded-full mb-6 mx-auto border-2 border-primary/20">
                <span className="text-2xl font-bold text-primary">1</span>
              </div>
              <h4 className="text-xl font-semibold mb-4">
                一次填写，梦想无限
              </h4>
              <p className="text-muted-foreground">
                告诉我们关于你理想旅行的信息——目的地、日期、风格、预算和偏好。我们精心设计的表单能在几分钟内记录所有内容。
              </p>
            </div>
            <div className="text-center">
              <div className="flex items-center justify-center w-16 h-16 bg-secondary/20 rounded-full mb-6 mx-auto border-2 border-secondary/40">
                <span className="text-2xl font-bold text-foreground">2</span>
              </div>
              <h4 className="text-xl font-semibold mb-4">
                AI 智能体接管
              </h4>
              <p className="text-muted-foreground">
                专业 AI 智能体协同处理航班、住宿、活动和预算——所有操作都在后台无缝进行。
              </p>
            </div>
            <div className="text-center">
              <div className="flex items-center justify-center w-16 h-16 bg-accent/10 rounded-full mb-6 mx-auto border-2 border-accent/20">
                <span className="text-2xl font-bold text-accent">3</span>
              </div>
              <h4 className="text-xl font-semibold mb-4">
                行程单已完成
              </h4>
              <p className="text-muted-foreground">
                获取完整的每日行程计划，包含航班、住宿、活动、费用和预订链接——全部精心整理。
              </p>
            </div>
          </div>
        </div>

        {/* Feature Cards */}
        <div className="mt-20">
          <h3 className="text-3xl font-bold text-center mb-12">
            为什么选择 TripCraft AI
          </h3>
          <div className="grid grid-cols-1 gap-8 sm:grid-cols-2 lg:grid-cols-3">
            <Card className="hover:shadow-lg transition-shadow border-primary/20 hover:border-primary/40">
              <CardHeader>
                <div className="flex items-center justify-center w-12 h-12 bg-primary/10 rounded-lg mb-4">
                  <Sparkles className="w-6 h-6 text-primary" />
                </div>
                <CardTitle className="text-lg">
                  AI 驱动的智能
                </CardTitle>
              </CardHeader>
              <CardContent>
                <CardDescription>
                  能够理解您的旅行风格并
                  制定个性化行程的多智能体AI系统，感觉就像专为您定制的一样。
                </CardDescription>
              </CardContent>
            </Card>

            <Card className="hover:shadow-lg transition-shadow border-accent/20 hover:border-accent/40">
              <CardHeader>
                <div className="flex items-center justify-center w-12 h-12 bg-accent/10 rounded-lg mb-4">
                  <MapPin className="w-6 h-6 text-accent" />
                </div>
                <CardTitle className="text-lg">隐藏珍宝发现</CardTitle>
              </CardHeader>
              <CardContent>
                <CardDescription>
                  超越旅游陷阱。我们为您找到独特的体验、本地活动和小众景点，完美匹配您的兴趣。
                </CardDescription>
              </CardContent>
            </Card>

            <Card className="hover:shadow-lg transition-shadow border-secondary/30 hover:border-secondary/50">
              <CardHeader>
                <div className="flex items-center justify-center w-12 h-12 bg-secondary/20 rounded-lg mb-4">
                  <Zap className="w-6 h-6 text-foreground" />
                </div>
                <CardTitle className="text-lg">即时规划</CardTitle>
              </CardHeader>
              <CardContent>
                <CardDescription>
                  无需再花时间研究和比较。瞬间获得完整的
                  行程计划，一切都完美平衡以满足
                  您的需求。
                </CardDescription>
              </CardContent>
            </Card>

            <Card className="hover:shadow-lg transition-shadow border-primary/20 hover:border-primary/40">
              <CardHeader>
                <div className="flex items-center justify-center w-12 h-12 bg-primary/10 rounded-lg mb-4">
                  <Star className="w-6 h-6 text-primary" />
                </div>
                <CardTitle className="text-lg">智能记忆</CardTitle>
              </CardHeader>
              <CardContent>
                <CardDescription>
                  随着时间推移从您的偏好中学习。每次旅行都会变得更加
                  个性化，因为我们的AI会记住您喜欢什么。
                </CardDescription>
              </CardContent>
            </Card>

            <Card className="hover:shadow-lg transition-shadow border-accent/20 hover:border-accent/40">
              <CardHeader>
                <div className="flex items-center justify-center w-12 h-12 bg-accent/10 rounded-lg mb-4">
                  <Calendar className="w-6 h-6 text-accent" />
                </div>
                <CardTitle className="text-lg">完成协调</CardTitle>
              </CardHeader>
              <CardContent>
                <CardDescription>
                  航班、酒店、活动和预算——一切协调无缝
                  无冲突，无压力，只需一个完美的执行计划。
                </CardDescription>
              </CardContent>
            </Card>

            <Card className="hover:shadow-lg transition-shadow border-secondary/30 hover:border-secondary/50">
              <CardHeader>
                <div className="flex items-center justify-center w-12 h-12 bg-secondary/20 rounded-lg mb-4">
                  <Heart className="w-6 h-6 text-foreground" />
                </div>
                <CardTitle className="text-lg">精心制作</CardTitle>
              </CardHeader>
              <CardContent>
                <CardDescription>
                  每个细节都经过深思熟虑，不仅创造一次旅行，更创造一种真正神奇且个性化的体验。
                </CardDescription>
              </CardContent>
            </Card>
          </div>
        </div>

        {/* CTA Section */}
        <div className="mt-20 text-center bg-primary/5 rounded-2xl py-16 px-8 border border-primary/10">
          <h3 className="text-3xl font-bold mb-6">
            让旅行规划变得神奇？
          </h3>
          <p className="text-lg text-muted-foreground mb-8 max-w-2xl mx-auto">
            别再花几个小时规划了，开始体验吧。让我们的AI
            为您创造完美的旅程。
          </p>
          <Button size="lg" className="bg-primary hover:bg-primary/90">
            <Plane className="w-4 h-4 mr-2" />
            立即开始规划
          </Button>
        </div>
      </main>
    </div>
  );
}
