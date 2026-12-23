def assert_common(response, status_code=200, errno=0, errmsg="成功"):
    """公共断言"""
    assert response.status_code == status_code
    assert response.json().get("errno") == errno
    assert errmsg in response.json().get("errmsg", "")
