import json

def read_json(file_path):
    """读取JSON测试数据，返回参数化格式"""
    test_data = []
    with open(file_path, "r", encoding="utf-8") as f:
        json_data = json.load(f)
        for case_data in json_data:
            test_data.append(tuple(case_data.values()))
    return test_data