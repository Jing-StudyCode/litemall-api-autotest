import allure

from api.cart_api import CartApi
from api.goods_api import GoodsApi
from tools.common_assert import assert_common

@allure.feature("购物车模块")
class TestCart:

    product_id = None

    def setup_class(self):
        self.cart_api = CartApi()
        self.goods_api = GoodsApi()

    @allure.story("加入购物车")
    def test_01_add_cart(self, login_token):
        """登录后加入购物车"""
        # 设置Token
        self.cart_api.set_token(login_token)
        self.goods_api.set_token(login_token)

        # 先获取商品ID和productId
        response = self.goods_api.get_index()
        goods_id = response.json()["data"]["newGoodsList"][0]["id"]

        # 获取商品详情拿productId
        detail = self.goods_api.get_detail(goods_id)
        TestCart.product_id = detail.json()["data"]["specificationList"][0]["valueList"][0]["id"]

        # 加入购物车
        response = self.cart_api.add(goods_id, 2, TestCart.product_id)
        assert_common(response)

    @allure.story("查看购物车")
    def test_02_cart_list(self, login_token):
        """查看购物车列表"""
        self.cart_api.set_token(login_token)
        response = self.cart_api.get_list()
        assert_common(response)
        assert response.json()["data"]["cartTotal"]["goodsCount"] > 0