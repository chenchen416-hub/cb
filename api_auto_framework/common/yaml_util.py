import yaml

def read_yaml(yaml_path):
    """
    读取 yaml 文件的数据
    :param yaml_path: yaml 文件的绝对路径
    :return: 解析后的字典/列表
    """
    with open(yaml_path, mode='r', encoding='utf-8') as f:
        value = yaml.safe_load(f)
        return value