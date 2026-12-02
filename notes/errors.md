# 错误本

规矩：**每撞一个错，就在这里加一条。** 不看格式，看有没有写"我当时以为……"——那句才是你自己的东西。

用法：卡住时先翻这里，看是不是同一个坑。同一个错犯三次，说明没记住，要回头重看那一节。

---

## 2026-11-30 · Day 2

### ① TypeError：字符串不能加数字

**错的代码**

```python
your_age = input("你几岁？")
print(your_age + 1)
```

**报错（原样）**

```
Traceback (most recent call last):
  File "C:\Users\wy\Desktop\Restart\code\day2.py", line 16, in <module>
    print(your_age + 1)
TypeError: can only concatenate str (not "int") to str
```

**我当时以为**：我输入的是 20，20 就是数字，所以能加 1。

**真正原因**：`input()` 拿回来的永远是**字符串** `"20"`，不是数字 `20`。字符串只能和字符串拼接（`"20" + "1"` → `"201"`），不能和数字相加。

**验证方法**

```python
print(type(your_age))     # 输出 <class 'str'> —— 亲眼看到它是字符串
```

**正确写法**

```python
print(int(your_age) + 1)      # 先翻译成数字，再算 → 21
# 或者一步到位：
age2 = int(input("你几岁？"))
```

**一句话教训**：`input()` 只负责收字符，不猜你的意图。要数字，自己写 `int()`。

---

### ② ValueError：`int()` 翻译不了的内容

**错的代码**

```python
int("abc")
```

**报错（原样）**

```
ValueError: invalid literal for int() with base 10: 'abc'
```

**我当时以为**（2026-12-02 Day 3 真撞了一次）：`abc` 是 `input` 收进来的，是 `input` 翻译不了它。

**真正原因**：`int()` 要求整个字符串从头到尾就是一个完整的整数，多一个字符都不行。

**正确写法**：要么保证输入是数字，要么用 `try/except` 接住这个错（以后再学）。

**一句话教训**：`TypeError` 是**类型放错了**，`ValueError` 是**类型对但内容不对**。

---

### ③ NameError：用了不存在的变量名

**错的代码**

```python
print(你好，name)
```

**报错（原样）**

```
NameError: name '你好' is not defined
```

**我当时以为**：这就是一句打招呼的话，应该能打出来。

**真正原因**：`你好` 没加引号，Python 把它当成**变量名**，去变量表里找一个叫"你好"的变量——不存在，于是报错。而且 `，` 是中文逗号，Python 也不认。

**正确写法**

```python
print(f"你好，{name2}")
```

**一句话教训**：代码里所有**文字**都必须包在引号里。不加引号的一律被当成变量名。

---

### ④ SyntaxError：在交互模式里敲系统命令

**错的代码**

```python
>>> python day2.py
```

**报错（原样）**

```
SyntaxError: invalid syntax
```

**我当时以为**：这不就是我刚在终端敲的命令吗。

**真正原因**：`>>>` 是 Python **交互模式**（REPL），它只认 Python 代码，不认系统命令。`python day2.py` 不是合法 Python 语句。

**正确写法**：先 `exit()` 退出，回到 `PS>` 提示符，再敲 `python day2.py`。

**一句话教训**

| 敲什么 | 结果 |
|---|---|
| `py` 或 `python` | 进交互模式，提示符变 `>>>`，一行一行执行 |
| `python day2.py` | 执行文件，跑完回 `PS>` |
| `exit()` | 从 `>>>` 退回 `PS>` |

---

## 待补充

- 每次遇到新错，复制上面格式加一条
- "我当时以为"这一栏必须自己写，别人写的不算
