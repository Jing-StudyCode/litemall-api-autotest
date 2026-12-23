from api.base_api import BaseApi

class AuthApi(BaseApi):
    """登录注册接口"""

    def login(self, username, password):
        """登录"""
        path = "/wx/auth/login"
        data = {"username": username, "password": password}
        return self.post(path, json_data=data)