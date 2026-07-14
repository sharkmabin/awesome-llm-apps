
import sys
from datetime import datetime
from db.config import get_social_media_db_path
from tools.social.x_scraper import crawl_x_profile


def main():
    print(f"开始在 {datetime.now().isoformat()} 处抓取 X.com 内容")
    db_path = get_social_media_db_path()

    try:
        print("正在运行X.com信息抓取器")
        posts = crawl_x_profile("home", db_file=db_path)
        print(f"X.com 内容抓取完成于 {datetime.now().isoformat()}")
        print(f"从源中收集了 {posts} 条帖子")

    except Exception as e:
        print(f"执行 X.com 内容抓取时出错: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()