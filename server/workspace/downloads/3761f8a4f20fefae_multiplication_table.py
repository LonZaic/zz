# -*- coding: utf-8 -*-
"""
九九乘法表 (Multiplication Table)
打印经典的 9x9 乘法口诀表
"""

def print_multiplication_table():
    """打印上三角形式的九九乘法表"""
    for i in range(1, 10):          # 外层循环：1 到 9
        for j in range(1, i + 1):   # 内层循环：1 到 i
            # 格式化输出，每个式子占 8 个字符宽度，左对齐
            print(f"{j}x{i}={i * j:<2}", end="  ")
        print()  # 每行结束后换行

if __name__ == "__main__":
    print_multiplication_table()
