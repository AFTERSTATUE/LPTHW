from sys import argv
# read the WYSS section for how to run this
script, first, second, third = argv

print("The script is called:", script) # script:脚本
print("Your first variable is:", first) # variable: 变量
print("Your second variable is:", second)
print("Your third variable is:", third)

# 结合argv和input，获取更多参数
a =input()
print (a)
