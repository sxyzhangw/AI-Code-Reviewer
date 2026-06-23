# 🧪 CLI交互式测试 - 代码片段清单

## 📋 测试准备

1. **启动CLI:**
```powershell
python cli.py
```

2. **导入测试用例(可选):**
```python
from test_cases import *
print(TEST_SIMPLE_FUNCTION)  # 查看某个测试用例
```

---

## 🎯 测试场景与对应代码

### 场景1: 快速审查 - 简单函数

**复制以下代码到CLI:**
```
review def calculate_average(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    return average
```

**预期结果:**
- 评分: 7-8/10
- 指出缺少输入验证
- 建议添加docstring

---

### 场景2: Bug检测 - 除零错误

**复制以下代码到CLI:**
```
review def divide_numbers(a, b):
    result = a / b
    return result

def get_first_element(lst):
    return lst[0]
```

**预期结果:**
- 评分: 5-6/10
- 检测到除零风险
- 检测到空列表索引风险

---

### 场景3: 深度审查 - 完整类

**复制以下代码到CLI:**
```
review class ShoppingCart:
    def __init__(self):
        self.items = []
        self.total = 0
    
    def add_item(self, name, price, quantity):
        item = {
            'name': name,
            'price': price,
            'quantity': quantity
        }
        self.items.append(item)
        self.total += price * quantity
    
    def remove_item(self, name):
        for item in self.items:
            if item['name'] == name:
                self.items.remove(item)
                self.total -= item['price'] * item['quantity']
                break
    
    def checkout(self):
        if self.total == 0:
            return "Cart is empty"
        tax = self.total * 0.1
        final_total = self.total + tax
        receipt = f"Total: {final_total:.2f} (including tax: {tax:.2f})"
        self.items.clear()
        self.total = 0
        return receipt
```

**预期结果:**
- 评分: 6-7/10
- 多维度分析(代码质量、可维护性、性能等)
- 详细改进建议

---

### 场景4: 安全检查 - SQL注入

**复制以下代码到CLI:**
```
review import sqlite3

def get_user(username, password):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)
    return cursor.fetchone()

def display_user_input(user_input):
    html = f"<div>{user_input}</div>"
    return html
```

**操作步骤:**
```
mode security
```
然后粘贴上面的代码

**预期结果:**
- 评分: 3-4/10 (严重安全问题)
- 检测到SQL注入漏洞
- 检测到XSS漏洞
- 提供修复方案(参数化查询)

---

### 场景5: 风格检查 - 命名规范

**复制以下代码到CLI:**
```
review def fn(a, b, c):
    r = a + b * c
    return r

class cls:
    def __init__(self, n):
        self.n = n
    
    def m(self):
        return self.n * 2

x = 10
y = 20
temp_var_1 = x + y
result_final_output = temp_var_1 * 2
```

**操作步骤:**
```
mode style
```
然后粘贴上面的代码

**预期结果:**
- 评分: 4-5/10
- 指出命名不规范
- 建议使用有意义的变量名
- 建议遵循PEP 8规范

---

### 场景6: 性能问题检测

**复制以下代码到CLI:**
```
review def find_duplicates(lst):
    duplicates = []
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i] == lst[j] and lst[i] not in duplicates:
                duplicates.append(lst[i])
    return duplicates

def concatenate_strings(str_list):
    result = ""
    for s in str_list:
        result = result + s
    return result
```

**操作步骤:**
```
mode deep
```
然后粘贴上面的代码

**预期结果:**
- 评分: 5-6/10
- 指出O(n²)复杂度问题
- 建议使用集合优化
- 建议使用join()拼接字符串

---

### 场景7: Java代码审查

**操作步骤:**
```
lang java
mode quick
```

**复制以下代码到CLI:**
```
review public class UserService {
    private List<User> users = new ArrayList<>();
    
    public User findUser(String username) {
        for (User user : users) {
            if (user.getUsername().equals(username)) {
                return user;
            }
        }
        return null;
    }
    
    public void deleteUser(int id) {
        users.remove(id);
    }
}
```

**预期结果:**
- 识别Java语法
- 指出可能返回null的问题
- 建议添加异常处理

---

### 场景8: 文件审查测试

**操作步骤:**
```
file sample_codes.py
```

**预期结果:**
- 自动检测Python语言
- 审查整个文件
- 显示综合评分和建议

---

### 场景9: 批量审查测试

**操作步骤:**
```
batch
```

然后依次输入:
```
sample_codes.py
test_cases.py

```
(最后输入空行结束)

**预期结果:**
- 逐个审查两个文件
- 显示每个文件的审查结果

---

### 场景10: 流式输出测试

**操作步骤:**
```
stream
mode deep
```

然后粘贴较长的代码(如TEST_COMPLETE_CLASS)

**预期结果:**
- 审查结果逐字显示
- 实时看到AI的思考过程
- 用户体验更好

---

## 🔍 进阶测试

### 测试11: 递归问题检测

```
review def factorial(n):
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
```

**预期:** 检测到无限递归风险和性能问题

---

### 测试12: 资源泄漏检测

```
review def read_file(filepath):
    f = open(filepath, 'r')
    content = f.read()
    return content

def connect_db():
    import sqlite3
    conn = sqlite3.connect('test.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    return cursor.fetchall()
```

**预期:** 检测到文件和数据库连接未关闭

---

### 测试13: 并发安全问题

```
review counter = 0

def increment():
    global counter
    for _ in range(1000000):
        counter += 1
```

**预期:** 检测到竞态条件和线程安全问题

---

## ✅ 测试检查清单

完成以下测试后打勾:

- [ ] 简单函数审查 (场景1)
- [ ] Bug检测 (场景2)
- [ ] 深度审查完整类 (场景3)
- [ ] 安全漏洞检测 (场景4)
- [ ] 代码风格检查 (场景5)
- [ ] 性能问题分析 (场景6)
- [ ] Java代码审查 (场景7)
- [ ] 文件审查 (场景8)
- [ ] 批量审查 (场景9)
- [ ] 流式输出 (场景10)
- [ ] 模式切换正常工作
- [ ] 语言切换正常工作
- [ ] 统计信息显示正确
- [ ] 历史记录功能正常
- [ ] 错误提示友好

---

## 💡 测试技巧

### 技巧1: 对比不同模式的审查结果

```
mode quick
review <同一段代码>
# 记录结果

mode deep
review <同一段代码>
# 对比差异
```

### 技巧2: 测试边界情况

```
review def empty_function():
    pass

review 
# 空代码应该报错
```

### 技巧3: 测试多语言支持

```
lang python
review <Python代码>

lang java
review <Java代码>

lang javascript
review <JavaScript代码>
```

---

## 📊 记录测试结果

**测试日期:** ___________

**通过的测试:** _____ / 13

**发现的问题:**
1. ________________________________
2. ________________________________

**性能表现:**
- 平均响应时间: _____ 秒
- 最长响应时间: _____ 秒
- 是否有超时: □是 □否

**用户体验评分:** □优秀 □良好 □一般 □需改进

---

**开始测试吧!** 🚀
