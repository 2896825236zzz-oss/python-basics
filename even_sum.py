r"""输入一个正整数 n，计算 1 到 n 之间所有偶数的和。

运行方式（在 E:\Projects\python-basics 目录里打开终端）：
    E:\Python\程序\python.exe even_sum.py
"""


def read_positive_int():
    """反复读入，直到用户输入大于 0 的整数。"""
    while True:
        text = input("请输入一个正整数：").strip()
        try:
            n = int(text)
        except ValueError:
            print("要输入整数哦，比如 10。")
            continue
        if n <= 0:
            print("要大于 0 哦。")
            continue
        return n


def main():
    n = read_positive_int()

    total = 0
    for i in range(1, n + 1):
        if i % 2 == 0:
            total += i

    print(f"1 到 {n} 之间所有偶数的和是 {total}。")


if __name__ == "__main__":
    main()
