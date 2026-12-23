import allure
import pytest
from faker import Faker

from api.auth_api import AuthApi
from api.goods_api import GoodsApi
from api.cart_api import CartApi
from api.address_api import AddressApi
from api.order_api import OrderApi
from tools.common_assert import assert_common

@allure.feature("端到端业务流")
class TestE2EFlow:
    """完整购物流程：首页→登录→加购→地址→下单→查看订单"""

    fake = Faker("zh_CN")

    @allure.story("完整购物流程")
    def test_shopping_flow(self):
        """端到端：浏览商品 → 登录 → 加购 → 添加地址 → 下单 → 查看订单"""

        # 1. 浏览首页商品
        goods_api = GoodsApi()
        with allure.step("获取首页商品"):
            resp = goods_api.get_index()
            assert_common(resp)
            goods_id = resp.json()["data"]["newGoodsList"][0]["id"]

        # 2. 获取商品详情
        with allure.step("查看商品详情"):
            resp = goods_api.get_detail(goods_id)
            assert_common(resp)
            product_id = resp.json()["data"]["specificationList"][0]["valueList"][0]["id"]

        # 3. 登录
        auth_api = AuthApi()
        with allure.step("用户登录"):
            resp = auth_api.login("user123", "user123")
            assert_common(resp)
            token = resp.json()["data"]["token"]

        # 4. 加入购物车
        cart_api = CartApi()
        cart_api.set_token(token)
        with allure.step("加入购物车"):
            resp = cart_api.add(goods_id, 2, product_id)
            assert_common(resp)

        # 5. 添加收货地址
        address_api = AddressApi()
        address_api.set_token(token)
        with allure.step("添加收货地址"):
            address_data = {
                "name": self.fake.name(),
                "tel": self.fake.phone_number(),
                "country": "China",
                "province": "Beijing",
                "city": "Beijing",
                "county": "HaiDian",
                "areaCode": "110101",
                "postalCode": "100091",
                "addressDetail": "E2E测试地址",
                "isDefault": True
            }
            resp = address_api.save(address_data)
            assert_common(resp)
            address_id = resp.json()["data"]

        # 6. 提交订单
        order_api = OrderApi()
        order_api.set_token(token)
        with allure.step("提交订单"):
            resp = order_api.submit(address_id)
            assert_common(resp)
            order_id = resp.json()["data"]["orderId"]
            assert order_id > 0

        # 7. 查看订单
        with allure.step("查看订单列表"):
            resp = order_api.get_list()
            assert_common(resp)
            assert resp.json()["data"]["total"] >= 1