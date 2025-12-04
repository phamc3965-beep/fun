import random

print("🎲 欢迎来到人机对战骰子游戏！ 🎲")

# while True 意思是 "一直循环下去"，除非遇到 break 命令
while True:
    print("\n--------------------") # 打印一条分割线，好看一点
    input("按回车键 (Enter) 开始掷骰子...")  # 程序会在这里暂停，等你按回车

    # --- 游戏核心逻辑 (跟刚才一样) ---
    player = random.randint(1, 20)
    computer = random.randint(1, 20)

    print(f"你的点数: {player}")     # f"{变量}" 是一种更高级的写法，能把数字嵌入文字
    print(f"电脑点数: {computer}")

    if player > computer:
        print("结果：🎉 你赢了！")
    elif player < computer:
        print("结果：🤖 电脑赢了。")
    else:
        print("结果：🤝 平局。")
    
    # --- 询问是否继续 ---
    # input() 会接收你键盘输入的内容，并存到 choice 变量里
    
    choice = input("再玩一把吗？(输入 n 退出，其他键继续): ")
    
    # 如果(if) 你输入的是 'n' (不玩了)
    if choice == 'n':
        print("游戏结束，再见！👋")
        break  # <--- 这是一个"逃生门"，用来跳出循环，结束程序