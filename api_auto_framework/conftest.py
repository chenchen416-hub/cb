import pytest
from common.request_util import RequestUtil


@pytest.fixture(scope="session")
def api_session():
    """
    这是一个全局 fixture。
    如果有登录接口，在这里使用 req_util 发起登录，
    登录成功后，Cookie 会自动保存在 req_util.session 里。
    """
    print("\n[全局前置] 初始化 RequestUtil 和全局 Session")
    req_util = RequestUtil()

    # 模拟一次登录请求（假设的地址，仅做展示）
    # res = req_util.send_request("POST", "https://api.example.com/login", json={"user": "admin", "pwd": "123"})
    # print("[全局前置] 登录成功，Cookie已自动存入Session")

    # 将携带了 Session 状态的请求工具对象，传递给所有测试用例
    yield req_util

    print("\n[全局后置] 所有测试结束，关闭 Session 连接释放资源")
    req_util.session.close()