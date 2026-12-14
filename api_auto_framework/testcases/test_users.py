import pytest
import os
import allure
from common.yaml_util import read_yaml

# yaml_path = os.path.join(os.path.dirname(__file__), '../data/test_users.yaml')
#
#
# @allure.feature("模块一：用户管理系统")
# class TestUsers:
#
#     @allure.story("获取用户列表接口")
#     @pytest.mark.parametrize('caseinfo', read_yaml(yaml_path))
#     # 重点：参数里传入 api_session（这个名字必须和 conftest.py 里的函数名一模一样）
#     def test_get_user_list(self, api_session, caseinfo):
#         allure.dynamic.title(f"用例：{caseinfo['name']}")
#
#         req = caseinfo['request']
#         val = caseinfo['validate']
#
#         # 重点：直接使用传进来的 api_session 发请求。
#         # 如果前面在 conftest 登录过，这里发请求会自动带上登录的 Cookie
#         res = api_session.send_request(
#             method=req['method'],
#             url=req['url'],
#             params=req['params']
#         )
#
#         res_json = res.json()
#         assert res.status_code == val['status_code']
#         assert res_json['page'] == val['expected_page']

yaml_path=os.path.join(os.path.dirname((__file__)),'../data/test_user.yaml')
@allure.feature("模块一：用户管理系统")
    @allure.story("获取用户列表接口")
    @pytest.mark.parametrize('caseinfo',read_yaml(yaml_path))
    def test_get_user_lis(self,api_session,caseinfo):
        allure.dynamic.title(f"用例：{caseinfo['name']}")
        req = caseinfo['request']
        val = caseinfo['validate']
        res=api_session.send_request(
            method=req['method'],
            url=req['url'],
            params=req['params']
        )
        res_json=res.json()
