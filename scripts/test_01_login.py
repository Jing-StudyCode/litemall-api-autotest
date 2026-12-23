import allure
import pytest

from api.auth_api import AuthApi
from tools.common_assert import assert_common
from tools.read_json import read_json
from config import PROJECT_PATH
import os

@allure.feature("登录模块")
class TestLogin:

    def setup_class(self):
        self.auth_api = AuthApi()

    @allure.story("登录接口-数据驱动")
    @pytest.mark.parametrize(
        "username, password, status, errno, errmsg",
        read_json(os.path.join(PROJECT_PATH, "data", "login_data.json"))
    )
    def test_login(self, username, password, status, errno, errmsg):
        """登录接口参数化测试"""
        response = self.auth_api.login(username, password)
        assert_common(response, status_code=status, errno=errno, errmsg=errmsg)