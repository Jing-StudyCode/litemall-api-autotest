from api.base_api import BaseApi

class GoodsApi(BaseApi):
    """商品接口"""

    def get_index(self):
        """获取首页数据"""
        path = "/wx/home/index"
        return self.get(path)

    def search(self, keyword, page=1, limit=10):
        """搜索商品"""
        path = "/wx/goods/list"
        params = {"keyword": keyword, "page": page, "limit": limit, "categoryId": 0}
        return self.get(path, params=params)

    def get_detail(self, goods_id):
        """获取商品详情"""
        path = "/wx/goods/detail"
        params = {"id": goods_id}
        return self.get(path, params=params)