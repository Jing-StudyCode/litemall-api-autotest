import allure

from api.goods_api import GoodsApi
from tools.common_assert import assert_common

@allure.feature("商品模块")
class TestGoods:

    goods_id = None

    def setup_class(self):
        self.goods_api = GoodsApi()

    @allure.story("获取首页数据")
    def test_01_get_index(self):
        """获取首页商品列表"""
        response = self.goods_api.get_index()
        assert_common(response)
        # 提取第一个商品ID
        TestGoods.goods_id = response.json()["data"]["newGoodsList"][0]["id"]
        assert TestGoods.goods_id is not None

    @allure.story("搜索商品")
    def test_02_search(self):
        """搜索商品"""
        response = self.goods_api.search("母亲节")
        assert_common(response)
        assert response.json()["data"]["total"] >= 1

    @allure.story("商品详情")
    def test_03_goods_detail(self):
        """查看商品详情"""
        response = self.goods_api.get_detail(TestGoods.goods_id)
        assert_common(response)
        assert response.json()["data"]["info"]["id"] == TestGoods.goods_id