from api.base_api import BaseApi

class AddressApi(BaseApi):
    """地址接口"""

    def save(self, address_data):
        """添加地址"""
        path = "/wx/address/save"
        return self.post(path, json_data=address_data, need_token=True)

    def get_list(self):
        """查看地址列表"""
        path = "/wx/address/list"
        return self.get(path, need_token=True)