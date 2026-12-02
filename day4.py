# ---------- 第一段：while 倒数 ----------
count = 3

while count > 0:
    print(count)
    count = count - 1

print("起飞")

# ---------- 第二段：for 数 l ----------
text = "hello world"

l_count = 0

for ch in text:
    if ch == "l":
        l_count = l_count + 1

print("l 的个数是:", l_count)
