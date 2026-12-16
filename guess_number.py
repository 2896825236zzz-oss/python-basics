r"""猜数字小游戏：程序随机想一个 1~100 的整数，你来猜。

运行方式（在 E:\Projects\python-basics 目录里打开终端）：
    E:\Python\程序\python.exe guess_number.py
"""

import random


def main():
    answer = random.randint(1, 100)
    tries = 0
    print("我想好了一个 1 到 100 之间的整数，来猜猜看！")

    while True:
        text = input("请输入你的猜测（输入 q 退出）：").strip()

        if text.lower() == "q":
            print(f"好吧，答案是 {answer}。下次再来！")
            break

        try:
            guess = int(text)
        except ValueError:
            print("要输入整数哦，比如 50。")
            continue

        if guess < 1 or guess > 100:
            print("范围是 1 到 100，别跑太远啦。")
            continue

        tries += 1

        if guess < answer:
            print("小了，再试试。")
        elif guess > answer:
            print("大了，再试试。")
        else:
            print(f"猜对了！答案就是 {answer}，你一共猜了 {tries} 次。")
            break


if __name__ == "__main__":
    main()
