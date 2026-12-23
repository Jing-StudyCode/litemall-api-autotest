import requests
import logging

from config import BASE_URL

class BaseApi:
    """接口基类"""

    def __init__(self):
        self.base_url = BASE_URL
        self.token = None
        self.logger = logging.getLogger()

    def set_token(self, token):
        """设置Token"""
        self.token = token

    def _get_headers(self, need_token=False):
        """构造请求头"""
        headers = {"Content-Type": "application/json"}
        if need_token and self.token:
            headers["X-Litemall-Token"] = self.token
        return headers

    def get(self, path, params=None, need_token=False):
        """封装GET请求"""
        url = self.base_url + path
        headers = self._get_headers(need_token)
        self.logger.info(f"GET {url} params={params}")
        response = requests.get(url, params=params, headers=headers)
        self.logger.info(f"响应: {response.status_code} {response.text[:200]}")
        return response

    def post(self, path, json_data=None, need_token=False):
        """封装POST请求"""
        url = self.base_url + path
        headers = self._get_headers(need_token)
        self.logger.info(f"POST {url} data={json_data}")
        response = requests.post(url, json=json_data, headers=headers)
        self.logger.info(f"响应: {response.status_code} {response.text[:200]}")
        return response