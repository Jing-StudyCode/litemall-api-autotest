# 轻商城（Litemall）电商系统接口自动化测试框架

基于 **Python + Requests + Pytest** 的电商系统接口自动化测试框架，采用接口分层封装设计，支持数据驱动、Token 鉴权、接口关联、Faker 造数和 Allure 可视化报告。

## 🛠️ 技术栈

| 类别 | 技术 |
|------|------|
| 编程语言 | Python 3.x |
| 接口测试 | Requests |
| 测试框架 | Pytest |
| 测试报告 | Allure 2 |
| 数据驱动 | JSON + parametrize |
| 造数工具 | Faker |
| 日志管理 | logging（按天滚动） |
| CI/CD | GitHub Actions |

## 📂 项目结构

```text
litemall-api-autotest/
├── api/                    # 接口封装层
│   ├── base_api.py         # 接口基类（统一请求、Token、日志）
│   ├── auth_api.py         # 登录注册接口
│   ├── goods_api.py        # 商品接口
│   ├── cart_api.py         # 购物车接口
│   ├── address_api.py      # 地址接口
│   └── order_api.py        # 订单接口
├── data/                   # 测试数据
│   └── login_data.json     # 登录数据驱动
├── scripts/                # 测试用例
│   ├── test_01_login.py    # 登录模块（数据驱动）
│   ├── test_02_goods.py    # 商品模块
│   ├── test_03_cart.py     # 购物车模块
│   ├── test_04_address.py  # 地址模块
│   ├── test_05_order.py    # 订单模块
│   └── test_06_e2e_flow.py # 端到端业务流
├── tools/                  # 工具类
│   ├── common_assert.py    # 公共断言
│   └── read_json.py        # JSON 数据读取
├── config.py               # 配置文件
├── conftest.py             # Pytest Fixture（登录、日志）
├── pytest.ini              # Pytest 配置
├── requirements.txt        # 依赖清单
└── README.md               # 项目说明
```

## 🚀 快速开始

### 1. 环境准备

```bash
# 安装依赖
pip install -r requirements.txt

# 修改配置
# 编辑 config.py，设置 BASE_URL 为你的测试环境地址
```

### 2. 运行测试

```bash
# 运行所有测试
pytest

# 运行指定模块
pytest scripts/test_01_login.py -v

# 运行并生成 Allure 报告
pytest --alluredir=report
```

### 3. 查看报告

```bash
allure serve report
```

## 💡 框架设计亮点

### 1. 接口分层封装
- 每个业务模块独立接口类，继承 BaseApi 基类
- 测试用例只调用接口方法，不关心底层请求细节
- 接口改动只需修改对应接口类，维护成本降低约 50%

### 2. BaseApi 基类
- 统一封装 GET/POST 请求方法
- 自动处理 Content-Type 请求头
- Token 鉴权统一管理，通过 `need_token` 参数控制
- 请求与响应自动日志记录，便于追溯

### 3. 数据驱动
- 测试数据存储在 JSON 文件中，与代码完全分离
- 使用 `@pytest.mark.parametrize` 参数化执行
- 新增测试场景只需补充 JSON 数据，无需修改用例代码

### 4. 接口关联方案
- **Token 关联**：Pytest fixture 会话级共享登录 Token
- **数据关联**：goods_id、product_id、address_id 等动态提取传递
- **端到端流**：支持首页→登录→加购→地址→下单→查看订单全链路测试

### 5. Faker 造数
- 地址等测试数据使用 Faker 随机生成
- 解决数据依赖和重复问题，数据类用例通过率 100%
- 支持中文本地化造数（姓名、手机号、地址等）

### 6. 测试报告与日志
- **Allure 可视化报告**：支持用例分类、步骤展示、错误堆栈
- **日志体系**：基于 logging 封装，按天滚动，保留 3 天
- **公共断言**：统一封装状态码、业务码、错误信息断言

### 7. Pytest Fixture
- 会话级日志初始化 fixture
- 会话级登录 Token fixture，一次登录全测试会话共享
- conftest.py 统一管理，跨用例/跨文件共享

## 📊 测试覆盖

| 模块 | 接口 | 用例数 | 说明 |
|------|------|--------|------|
| 登录模块 | 登录 | 5 条 | 数据驱动（成功/用户不存在/密码错误等） |
| 商品模块 | 首页/搜索/详情 | 3 条 | 商品浏览全流程 |
| 购物车模块 | 加购/列表 | 2 条 | Token 鉴权 + 接口关联 |
| 地址模块 | 添加/列表 | 2 条 | Faker 随机造数 |
| 订单模块 | 结算/提交/列表 | 3 条 | 完整下单流程 |
| 端到端流 | 全链路 | 1 条 | 首页→登录→加购→地址→下单→查单 |
| **合计** | **15+** | **16 条** | 覆盖电商核心购物流程 |

## 🔧 核心技术点

- **接口鉴权**：X-Litemall-Token 请求头传递，fixture 统一管理
- **接口关联**：动态参数提取与传递（类变量 + fixture）
- **参数化**：JSON 数据驱动 + pytest.mark.parametrize
- **断言封装**：统一公共断言方法（HTTP 状态码 + 业务码 + 错误信息）
- **日志管理**：TimedRotatingFileHandler 按天滚动，控制台+文件双输出
- **测试分层**：api 接口层 + scripts 用例层 + tools 工具层
- **CI/CD**：支持 GitHub Actions 持续集成

## 📝 项目说明

本项目为个人学习实战项目，基于轻商城（Litemall）电商系统进行接口自动化测试练习，旨在掌握接口自动化测试框架设计能力。
