import allure

from api.order_api import OrderApi
from api.cart_api import CartApi
from api.goods_api import GoodsApi
from api.address_api import AddressApi
from tools.common_assert import assert_common
from faker import Faker

@allure.feature("订单模块")
class TestOrder:

    order_id = None
    fake = Faker("zh_CN")

    def setup_class(self):
        self.order_api = OrderApi()
        self.cart_api = CartApi()
        self.goods_api = GoodsApi()
        self.address_api = AddressApi()

    @allure.story("结算商品")
    def test_01_checkout(self, login_token):
        """购物车结算"""
        # 设置Token
        for api in [self.order_api, self.cart_api, self.goods_api, self.address_api]:
            api.set_token(login_token)

        # 确保购物车有商品
        response = self.goods_api.get_index()
        goods_id = response.json()["data"]["newGoodsList"][0]["id"]
        detail = self.goods_api.get_detail(goods_id)
        product_id = detail.json()["data"]["specificationList"][0]["valueList"][0]["id"]
        self.cart_api.add(goods_id, 1, product_id)

        # 结算
        response = self.order_api.checkout()
        assert_common(response)
        assert response.json()["data"]["goodsTotalPrice"] > 0

    @allure.story("提交订单")
    def test_02_submit_order(self, login_token):
        """提交订单"""
        for api in [self.order_api, self.address_api]:
            api.set_token(login_token)

        # 先添加一个地址
        address_data = {
            "name": self.fake.name(),
            "tel": self.fake.phone_number(),
            "country": "China",
            "province": "Beijing",
            "city": "Beijing",
            "county": "HaiDian",
            "areaCode": "110101",
            "postalCode": "100091",
            "addressDetail": "测试地址",
            "isDefault": True
        }
        addr_resp = self.address_api.save(address_data)
        address_id = addr_resp.json()["data"]

        # 提交订单
        response = self.order_api.submit(address_id)
        assert_common(response)
        TestOrder.order_id = response.json()["data"]["orderId"]
        assert TestOrder.order_id > 0

    @allure.story("查看订单列表")
    def test_03_order_list(self, login_token):
        """查看订单列表"""
        self.order_api.set_token(login_token)
        response = self.order_api.get_list()
        assert_common(response)
        assert response.json()["data"]["total"] >= 1