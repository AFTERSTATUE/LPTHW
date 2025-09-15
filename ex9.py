#Here's some new strange stuff, remember type it exactly.

days = "Mon Tue Wed Thu Fri Sat Sun"
months = "Jan\nFeb\nMar\nApr\nMay\nJun\nAug"

print("Here are the days: ", days)
print("Here are the months: ", months)

print("""
There's something going on here.
With the three double--quotes.
We'll be able to type as much as we like.
Even 4 lines if we want, or 5, or 6.
""")
#你必须这样输入 """ ，而不能这样输入 " " " ，也就是说中间不能加空格。
#如果我想让月份另起一行开始打印怎么办？
# 你只需要在字符串前面加 \n 即可，就像这样："\nJan \nFeb \nMar \nApr \nMay \nJun \nJul \nAug" 。