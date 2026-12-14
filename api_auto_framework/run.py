import os
import pytest

if __name__ == '__main__':
    print("====== 开始执行接口自动化测试 ======")

    # 1. 运行 pytest。它会自动去读取 pytest.ini 里的配置来执行用例并生成数据到 temps 目录
    pytest.main()

    print("====== 测试执行完毕，正在生成报告 ======")

    # 2. 自动生成 Allure 静态 HTML 报告到 report 目录
    os.system("allure generate ./temps -o ./report --clean")

    # 3. （可选）自动在浏览器中打开生成的报告。
    # 如果你不想每次运行都自动弹网页，可以把下面这行代码注释掉（前面加 #）
    # os.system("allure serve ./temps")