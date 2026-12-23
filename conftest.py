import pytest
import os
import logging
from logging.handlers import TimedRotatingFileHandler

from api.auth_api import AuthApi
from config import PROJECT_PATH

# ---------- 日志配置 ----------
@pytest.fixture(scope="session", autouse=True)
def setup_logging():
    """初始化日志"""
    log_dir = os.path.join(PROJECT_PATH, "log")
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    log_file = os.path.join(log_dir, "api.log")
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    # 文件处理器：按天滚动，保留3天
    file_handler = TimedRotatingFileHandler(
        log_file, when="midnight", interval=1, backupCount=3, encoding="utf-8"
    )
    file_handler.setFormatter(
        logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    )

    # 控制台处理器
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(
        logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    )

    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    # 避免重复添加处理器
    if not logger.handlers:
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

# ---------- 登录 fixture ----------
@pytest.fixture(scope="session")
def login_token():
    """登录获取Token，整个测试会话共享"""
    auth = AuthApi()
    response = auth.login("user123", "user123")
    token = response.json()["data"]["token"]
    logging.info(f"登录成功，Token: {token[:20]}...")
    return token