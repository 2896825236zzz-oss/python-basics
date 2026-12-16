r"""打印 9×9 乘法口诀表（从“一一得一”到“九九八十一”）。

运行方式（在 E:\Projects\python-basics 目录里打开终端）：
    E:\Python\程序\python.exe times_table.py
"""


def main():
    for i in range(1, 10):
        row = []
        for j in range(1, i + 1):
            row.append(f"{j}×{i}={i * j:2d}")
        print("\t".join(row))


if __name__ == "__main__":
    main()
