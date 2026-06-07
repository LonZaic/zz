import random

def guess_number():
    """猜数字小游戏：系统随机生成1-100之间的数字，你来猜。"""
    target = random.randint(1, 100)
    attempts = 0

    print("========================")
    print("   欢迎来到猜数字游戏！")
    print(" 我心里想了一个 1~100 的数字")
    print("========================")

    while True:
        try:
            guess = input("\n请输入你的猜测：").strip()

            if not guess:
                print("输入不能为空，请输入一个数字。")
                continue

            guess = int(guess)
            attempts += 1

            if guess < 1 or guess > 100:
                print("数字范围是 1~100，请重新输入。")
                continue

            if guess < target:
                print("太小了，再大一点！")
            elif guess > target:
                print("太大了，再小一点！")
            else:
                print(f"\n🎉 恭喜你猜对了！答案就是 {target}")
                print(f"你一共猜了 {attempts} 次。")
                break

        except ValueError:
            print("请输入一个有效的整数！")

if __name__ == "__main__":
    guess_number()
