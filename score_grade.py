r"""输入 0~100 的分数，输出对应的等级。

等级规则：
    90~100：优秀；80~89：良好；60~79：及格；0~59：不及格。

运行方式（在 E:\Projects\python-basics 目录里打开终端）：
    E:\Python\程序\python.exe score_grade.py
"""


def get_grade(score):
    """根据分数返回等级名称。"""
    if score >= 90:
        return "优秀"
    if score >= 80:
        return "良好"
    if score >= 60:
        return "及格"
    return "不及格"


def read_score():
    """反复读入，直到用户输入 0~100 的整数。"""
    while True:
        text = input("请输入分数（0~100）：").strip()
        try:
            score = int(text)
        except ValueError:
            print("要输入整数哦，比如 85。")
            continue
        if score < 0 or score > 100:
            print("分数要在 0 到 100 之间。")
            continue
        return score


def main():
    score = read_score()
    print(f"{score} 分对应的等级是：{get_grade(score)}")


if __name__ == "__main__":
    main()
