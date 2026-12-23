import allure
from faker import Faker

from api.address_api import AddressApi
from tools.common_assert import assert_common

@allure.feature("地址模块")
class TestAddress:

    address_id = None
    fake = Faker("zh_CN")

    def setup_class(self):
        self.address_api = AddressApi()

    @allure.story("添加收货地址")
    def test_01_add_address(self, login_token):
        """添加地址（Faker造随机数据）"""
        self.address_api.set_token(login_token)

        address_data = {
            "name": self.fake.name(),
            "tel": self.fake.phone_number(),
            "country": "China",
            "province": "Beijing",
            "city": "Beijing",
            "county": "HaiDian",
            "areaCode": "110101",
            "postalCode": "100091",
            "addressDetail": self.fake.address()[:20],
            "isDefault": True
        }

        response = self.address_api.save(address_data)
        assert_common(response)
        TestAddress.address_id = response.json()["data"]
        assert TestAddress.address_id > 0

    @allure.story("查看地址列表")
    def test_02_address_list(self, login_token):
        """查看地址列表"""
        self.address_api.set_token(login_token)
        response = self.address_api.get_list()
        assert_common(response)
        assert response.json()["data"]["total"] >= 1