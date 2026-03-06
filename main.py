name = input("请输入姓名：")
print(f"你好，{name}！")

mood = input("请输入你现在的心情（开心/难过）：")

if mood == "开心":
	greeting = "祝你像阳光一样灿烂！"
elif mood == "难过":
	greeting = "别担心，明天会更好！"
else:
	greeting = "祝你今天一切顺利！"

print(greeting)

with open("greeting.txt", "w", encoding="utf-8") as f:
	f.write(greeting)
