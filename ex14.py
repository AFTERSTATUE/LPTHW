from sys import argv

script, user_name, age = argv
 # 当你运行脚本的时候，记住一定要把你的名字赋给这个脚本，让 argv 接收到你的名字。
prompt = '> '

print(f"Hi {user_name},you're {age}-year-old, I'm the {script} script.")
print("I'd like to ask you a few questions.")
print(f"Do you like me {user_name}?")
likes = input(prompt)

print(f"Where do you live {user_name}?")
lives = input(prompt)

print("What kind of computer do you have?")
computer = input(prompt)

print(f"""
Alright, so you said {likes} about liking me.
You live in {lives}. Not sure where that is.
And you have a {computer} computer. Nice.
""")