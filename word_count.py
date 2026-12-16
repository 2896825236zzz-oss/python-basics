r"""统计一句英文里每个单词出现的次数。

运行方式（在 E:\Projects\python-basics 目录里打开终端）：
    E:\Python\程序\python.exe word_count.py

例子：
    输入：hello world hello
    输出：hello 出现 2 次；world 出现 1 次。
"""


def main():
    # split() 会把一句话按空格拆成一个列表（list），里面每个元素是一个单词。
    words = input("请输入一句英文（用空格分开单词）：").strip().lower().split()

    if not words:
        print("没有读到单词。")
        return

    # 字典（dict）用来记“单词 -> 出现次数”。
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1

    print("每个单词出现的次数：")
    for word, count in counts.items():
        print(f"{word}：{count} 次")


if __name__ == "__main__":
    main()
