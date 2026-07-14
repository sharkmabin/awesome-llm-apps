from dotenv import load_dotenv
from loguru import logger

# Load environment variables
logger.info("正在加载环境变量")
load_dotenv()
logger.info("环境变量加载完成")

# Import and setup logging configuration
from config.logger import setup_logging

# Configure logging with loguru
setup_logging(console_level="INFO")

from api.app import app

if __name__ == "__main__":
    logger.info("启动 TripCraft AI API 服务器")
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
