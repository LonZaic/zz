# -*- coding: utf-8 -*-
"""
九九乘法表 (Multiplication Table)
打印经典的 9x9 乘法表
"""

for i in range(1, 10):          # 行数 1~9
    for j in range(1, i + 1):   # 列数 1~i，下三角
        print(f"{j}x{i}={i*j:2d}", end="  ")
    print()                     # 每行末尾换行
