import requests


class RequestUtil:
    def __init__(self):
        # 实例化类时，自动创建一个全局的 Session 对象
        self.session = requests.Session()

    def send_request(self, method, url, **kwargs):
        print(f"\n[底层日志] 准备发送 {method} 请求到: {url}")

        # 核心改动：使用 session 来发请求，它会自动保存服务器返回的 Cookie
        res = self.session.request(method, url, **kwargs)

        print(f"[底层日志] 响应状态码: {res.status_code}")
        return res