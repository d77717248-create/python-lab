# day4-2：for 遍历字符串，数 l 的个数
text = "hello world"

l_count = 0

for ch in text:
    if ch == "l":
        l_count = l_count + 1

print("l 的个数是:", l_count)
