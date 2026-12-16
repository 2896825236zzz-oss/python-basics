r"""输入两个整数，输出它们的和、差、积、商。

运行方式（在 E:\Projects\python-basics 目录里打开终端）：
    E:\Python\程序\python.exe sum_two.py
"""


def read_int(prompt):
    """反复读入，直到用户输入合法的整数。"""
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("要输入整数哦，比如 12。")


def main():
    a = read_int("请输入第一个整数：")
    b = read_int("请输入第二个整数：")

    print(f"{a} + {b} = {a + b}")
    print(f"{a} - {b} = {a - b}")
    print(f"{a} * {b} = {a * b}")

    if b == 0:
        print("除数是 0，不能计算商。")
    else:
        print(f"{a} / {b} = {a / b:.2f}")


if __name__ == "__main__":
    main()
