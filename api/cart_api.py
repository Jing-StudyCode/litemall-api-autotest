from api.base_api import BaseApi

class CartApi(BaseApi):
    """购物车接口"""

    def get_goods_count(self):
        """获取购物车商品数量"""
        path = "/wx/cart/goodscount"
        return self.get(path, need_token=True)

    def add(self, goods_id, number, product_id):
        """加入购物车"""
        path = "/wx/cart/add"
        data = {"goodsId": goods_id, "number": number, "productId": product_id}
        return self.post(path, json_data=data, need_token=True)

    def get_list(self):
        """查看购物车"""
        path = "/wx/cart/index"
        return self.get(path, need_token=True)