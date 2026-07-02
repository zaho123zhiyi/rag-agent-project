"""
未整个工程提供一个绝对路径
"""
import os
from pathlib import Path

def get_project_root() -> str:
    """
    获取工程所在的跟目录
    :return: 字符串根目录
    """
    # 当前文件的绝对路径
    current_file = os.path.abspath(__file__)
    # 获取工程的根目录，先获取文件所在的文件夹绝对路径
    current_dir = os.path.dirname(current_file)
    # 获取工程根目录
    project_root = os.path.dirname(current_dir)      # D:\Program Files (x86)\AI大模型RAG与智能体开发_Agent项目

    return project_root

#   current_file = Path(__file__)
#     project_root = current_file.parents[1]        # # D:\Program Files (x86)\AI大模型RAG与智能体开发_Agent项目

def get_abs_path(relative_path: str) -> str:
    """
    传递相对路径，得到绝对路径
    :param relative_path:相对路径
    :return:绝对路径
    """
    # 将项目根目录与一个相对路径安全地拼接成一个完整的绝对路径
    project_root = get_project_root()
    return os.path.join(project_root, relative_path)



if __name__ == '__main__':
    print(get_abs_path("data/故障排除.txt"))
