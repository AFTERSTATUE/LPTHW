print("Mary had a little lamb.")
print("Its fleece was white as {}.".format('snow'))
#单引号或者双引号都可以用来创建字符串吗？
# 在 Python 里面，两个都可以，不过严格来讲，像 a 或者 snow 这种比较短的字符串应该用单引号。
print("And everywhere that Mary went.")
print("." * 10) # what'd that do?

end1 = "C"
end2 = "h"
end3 = "e"
end4 = "e"
end5 = "s"
end6 = "e"
end7 = "B"
end8 = "u"
end9 = "r"
end10 = "g"
end11 = "e"
end12 = "r"

#watch that comma at the end. try removing it to see what h
print(end1 + end2 + end3 + end4 + end5 + end6, end=' ') #end=' ' 能够使Cheese Burger 之间是空格而不是换行
print(end7 + end8 + end9 + end10 + end11 + end12) # 