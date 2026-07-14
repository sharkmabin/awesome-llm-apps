import os
from playwright.sync_api import sync_playwright
from tools.social.config import USER_DATA_DIR
from contextlib import contextmanager


def setup_session(TARGET_SITE):
    print("🔐 会话设置模式")
    print(f"正在浏览器中打开持久化配置文件: {USER_DATA_DIR}")
    print(f"请手动登录 {TARGET_SITE} 以建立您的会话")
    with sync_playwright() as playwright:
        os.makedirs(USER_DATA_DIR, exist_ok=True)
        browser_context = playwright.chromium.launch_persistent_context(
            user_data_dir=USER_DATA_DIR,
            headless=False,
            viewport={"width": 1280, "height": 800},
        )
        try:
            if browser_context.pages:
                page = browser_context.pages[0]
            else:
                page = browser_context.new_page()
            page.goto(TARGET_SITE)
            print("\n✅ 浏览器现已打开。请：")
            print("1. 手动登录您的账户")
            print("2. 根据需要浏览网站")
            print("3. 在终端中按下 Ctrl+C 完成\n")
            try:
                while True:
                    page.wait_for_timeout(1000)
            except KeyboardInterrupt:
                print("\n🔑 会话已保存！现在可以使用此会话运行监控任务。")
        finally:
            browser_context.close()


def setup_session_multi(TARGET_SITES):
    print("🔐 多站点会话设置模式")
    print(f"正在浏览器中打开持久化配置文件: {USER_DATA_DIR}")
    print(f"正在为 {len(TARGET_SITES)} 个站点设置会话：")
    for i, site in enumerate(TARGET_SITES, 1):
        print(f"  {i}. {site}")
    with sync_playwright() as playwright:
        os.makedirs(USER_DATA_DIR, exist_ok=True)
        browser_context = playwright.chromium.launch_persistent_context(
            user_data_dir=USER_DATA_DIR,
            headless=False,
            viewport={"width": 1280, "height": 800},
        )
        try:
            pages = []
            for i, site in enumerate(TARGET_SITES):
                if i == 0 and browser_context.pages:
                    page = browser_context.pages[0]
                else:
                    page = browser_context.new_page()
                print(f"📂 正在打开: {site}")
                page.goto(site)
                pages.append(page)

            print("\n✅ 所有网站已在单独标签页中打开。请：")
            print("1. 在每个标签页中手动登录您的账户")
            print("2. 根据需要浏览网站")
            print("3. 在终端中按下 Ctrl+C 完成\n")
            print("💡 提示：使用 Ctrl+Tab 在标签页之间切换")
            try:
                while True:
                    pages[0].wait_for_timeout(1000)
            except KeyboardInterrupt:
                print(f"\n🔑 为所有 {len(TARGET_SITES)} 个站点保存了会话！\" \"现在可以使用这些会话运行监控任务。")
        finally:
            browser_context.close()


@contextmanager
def create_browser_context():
    with sync_playwright() as playwright:
        browser_context = playwright.chromium.launch_persistent_context(
            user_data_dir=USER_DATA_DIR,
            headless=False,
            viewport={"width": 1280, "height": 800},
        )
        try:
            if browser_context.pages:
                page = browser_context.pages[0]
            else:
                page = browser_context.new_page()
            yield browser_context, page
        finally:
            browser_context.close()