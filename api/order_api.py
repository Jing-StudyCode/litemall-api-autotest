from api.base_api import BaseApi

class OrderApi(BaseApi):
    """订单接口"""

    def checkout(self, cart_id=0, address_id=0, coupon_id=0):
        """结算"""
        path = "/wx/cart/checkout"
        params = {
            "cartId": cart_id,
            "addressId": address_id,
            "couponId": coupon_id,
            "userCouponId": 0,
            "grouponRulesId": 0
        }
        return self.get(path, params=params, need_token=True)

    def submit(self, address_id, cart_id=0):
        """提交订单"""
        path = "/wx/order/submit"
        data = {
            "addressId": str(address_id),
            "cartId": str(cart_id),
            "couponId": "0",
            "userCouponId": "0",
            "grouponLinkId": 0,
            "grouponRulesId": 0,
            "message": ""
        }
        return self.post(path, json_data=data, need_token=True)

    def get_list(self, show_type=0, page=1, limit=10):
        """查看订单列表"""
        path = "/wx/order/list"
        params = {"showType": show_type, "page": page, "limit": limit}
        return self.get(path, params=params, need_token=True)