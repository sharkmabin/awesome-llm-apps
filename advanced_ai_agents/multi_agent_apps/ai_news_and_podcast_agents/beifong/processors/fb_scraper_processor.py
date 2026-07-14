
import sys
from datetime import datetime
from db.config import get_social_media_db_path
from tools.social.fb_scraper import crawl_facebook_feed


def main():
    print(f"正在启动facebook.com信息流抓取，时间：{datetime.now().isoformat()}")
    db_path = get_social_media_db_path()

    try:
        print("正在运行facebook.com信息抓取器")
        posts = crawl_facebook_feed("https://facebook.com", db_file=db_path)
        print(f"facebook.com 抓取完成于 {datetime.now().isoformat()}")
        print(f"从源中收集了 {posts} 条帖子")

    except Exception as e:
        print(f"执行 facebook.com 内容抓取时出错: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()