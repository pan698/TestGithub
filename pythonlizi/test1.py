import random
suiji=random.randint(1,10)
print("---------欢饮来到猜数字界面-------")
temp=input("开始猜数字\n")
guess=int(temp)
while guess!=suiji:
    temp=input("猜错了 请重新输入数字\n")
    guess=int(temp)
    if guess==suiji:
        print("猜对啦")
    else:
        if guess>suiji:
            print("猜大了")
        else:
            print("猜小了")
print("活动结束")
