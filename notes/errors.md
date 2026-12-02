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

## 2026-12-02 · Day 3 + Day 4

> 下面四条是今天的。"我当时以为"是照着你今天的原话和实际操作还原的，**哪句不是你的想法，你自己改掉**——这一栏只有你自己写的才算数。

### ⑤ 缩进错了：这行到底属于谁

**错的代码**

```python
count = 3
while count > 0:
    print(count)
    count = count - 1
    print("起飞")        # ← 多缩进了 4 格
```

**跑出来（原样）**

```
3
起飞
2
起飞
1
起飞
```

**我当时以为**：这行就是最后一句，打完一次就结束了。

**真正原因**：缩进 4 格 = 这行属于 `while` 的**循环体**，每绕一圈就执行一次。想让它只打一次，必须**顶格**（不缩进），写在 `while` 外面。

**验证方法**

```python
# 把 print("起飞") 改成顶格：
while count > 0:
    print(count)
    count = count - 1
print("起飞")            # 输出 3 / 2 / 1 / 起飞
```

**一句话教训**：一行属于谁，只看它**缩进几格**，不看它写在第几行。

---

### ⑥ 在错误的目录里打命令（一天撞了 4 次）

**错的命令（三种症状，同一个根因）**

```
PS C:\Users\wy\Desktop\Restart> python day4.py
C:\Python314\python.exe: can't open file 'C:\Users\wy\Desktop\Restart\day4.py': [Errno 2] No such file or directory

PS C:\Users\wy\Desktop\Restart> git add .
fatal: not a git repository (or any of the parent directories): .git

PS C:\Users\wy\Desktop\Restart\code> cd code
cd : 找不到路径 C:\Users\wy\Desktop\Restart\code\code，因为该路径不存在。
```

**我当时以为**：文件明明就在那儿，怎么会找不到。

**真正原因**：终端有一个"当前目录"，所有相对路径都从这里算。
- `python day4.py` → 只在**当前目录**找，不会去 `code\` 里找。
- `git` → 从当前目录**往上**找 `.git`；`Restart` 根目录不是仓库，仓库在 `code\`。
- `cd code` → 是"从当前目录再进一层 code"，已经在 code 里就会变成 `code\code`。

**验证方法**：先看提示符结尾。

| 提示符结尾 | 含义 | 该做什么 |
|---|---|---|
| `...\Restart>` | 在根目录 | 先 `cd code` |
| `...\Restart\code>` | 已经在仓库里 | 直接打命令，别再 `cd code` |

**一句话教训**：打任何命令之前，先看提示符最后那一截目录名。

---

### ⑦ 命令名拼错

**错的命令**

```
PS C:\Users\wy\Desktop\Restart\code> pyhthn day3.py
```

**报错（原样）**

```
pyhthn : 无法将"pyhthn"项识别为 cmdlet、函数、脚本文件或可运行程序的名称。
    + FullyQualifiedErrorId : CommandNotFoundException
```

**我当时以为**：代码又写错了。

**真正原因**：`python` 打成了 `pyhthn`。命令名本身就是程序名，拼错一个字母 = 叫了一个不存在的程序。**程序根本没启动**，所以跟代码一点关系都没有。

**一句话教训**：看到 `CommandNotFoundException` 先检查**拼写**，别去翻代码。

---

### ⑧ 文件是空的 / 没保存成功

**现象**

```
PS C:\Users\wy\Desktop\Restart\code> python day3.py
PS C:\Users\wy\Desktop\Restart\code> 
```

不报错，也不输出，光标直接回来了。

**我当时以为**：程序在跑，只是没结果。

**真正原因**：文件是 **0 字节**（空的）。空文件是合法的 Python 程序，跑起来什么都不做——所以既不报错也没输出。

**验证方法**

```
Get-Content day3.py          # 看文件里到底有没有东西
```

**这次还学到了两点**
- `Ctrl + S` 只在**编辑器有焦点**时才保存。焦点在终端时，`Ctrl+S` 是终端的"暂停输出"，不是保存。
- 看 VS Code 标签页文件名右边：**有个小圆点 = 还没保存**，圆点消失 = 存好了。

**一句话教训**：「新建了文件」和「文件里有代码并且已保存」是两个动作，中间必须按一次保存。

---

## 待补充

- 每次遇到新错，复制上面格式加一条
- "我当时以为"这一栏必须自己写，别人写的不算
