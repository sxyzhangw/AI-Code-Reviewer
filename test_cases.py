"""
测试用代码片段集合
包含各种常见代码问题,用于测试AI代码审查工具的不同审查模式
"""

# ============================================
# 测试1: 简单函数(适合快速审查)
# ============================================
TEST_SIMPLE_FUNCTION = '''
def calculate_average(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    return average
'''

# ============================================
# 测试2: 存在Bug的代码(检测错误)
# ============================================
TEST_WITH_BUGS = '''
def divide_numbers(a, b):
    result = a / b
    return result

def get_first_element(lst):
    return lst[0]

def convert_to_int(text):
    return int(text)
'''

# ============================================
# 测试3: 代码异味(Code Smells)
# ============================================
TEST_CODE_SMELLS = '''
def process_data(data):
    # 魔法数字
    if data > 95:
        status = "excellent"
    elif data > 80:
        status = "good"
    elif data > 60:
        status = "pass"
    else:
        status = "fail"
    
    # 重复代码
    result1 = data * 2 + 10
    result2 = data * 2 + 10
    result3 = data * 2 + 10
    
    # 过长的函数
    temp1 = result1 + result2
    temp2 = result2 + result3
    temp3 = temp1 + temp2
    final = temp3 * 2
    adjusted = final - 100
    normalized = adjusted / 1000
    rounded = round(normalized, 2)
    formatted = str(rounded)
    output = "Result: " + formatted
    print(output)
    return output
'''

# ============================================
# 测试4: 安全问题(SQL注入、XSS等)
# ============================================
TEST_SECURITY_ISSUES = '''
import sqlite3

def get_user(username, password):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    # SQL注入漏洞
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)
    return cursor.fetchone()

def display_user_input(user_input):
    # XSS漏洞
    html = f"<div>{user_input}</div>"
    return html

def load_config(config_file):
    # 路径遍历漏洞
    with open(config_file, 'r') as f:
        return f.read()
'''

# ============================================
# 测试5: 缺少文档和类型提示
# ============================================
TEST_NO_DOCS = '''
def calc(x, y):
    return x * y + x / y

def proc(data):
    result = []
    for item in data:
        if item > 0:
            result.append(item * 2)
    return result

class Helper:
    def __init__(self, name):
        self.name = name
    
    def run(self):
        print(f"Running {self.name}")
'''

# ============================================
# 测试6: 性能问题
# ============================================
TEST_PERFORMANCE_ISSUES = '''
def find_duplicates(lst):
    # O(n^2) 复杂度
    duplicates = []
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i] == lst[j] and lst[i] not in duplicates:
                duplicates.append(lst[i])
    return duplicates

def concatenate_strings(str_list):
    # 低效的字符串拼接
    result = ""
    for s in str_list:
        result = result + s
    return result

def search_in_list(target, lst):
    # 线性搜索(应该用集合或字典)
    for item in lst:
        if item == target:
            return True
    return False
'''

# ============================================
# 测试7: 异常处理缺失
# ============================================
TEST_NO_ERROR_HANDLING = '''
import json

def read_json_file(filepath):
    with open(filepath, 'r') as f:
        data = json.load(f)
    return data

def parse_date(date_string):
    from datetime import datetime
    return datetime.strptime(date_string, "%Y-%m-%d")

def access_dict(data, key):
    return data[key]
'''

# ============================================
# 测试8: 命名不规范
# ============================================
TEST_BAD_NAMING = '''
def fn(a, b, c):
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
'''

# ============================================
# 测试9: 递归问题
# ============================================
TEST_RECURSION_ISSUES = '''
def factorial(n):
    # 缺少基准情况和输入验证
    return n * factorial(n - 1)

def fibonacci(n):
    # 指数级复杂度,没有记忆化
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def sum_list(lst):
    # 不必要的递归
    if not lst:
        return 0
    return lst[0] + sum_list(lst[1:])
'''

# ============================================
# 测试10: 面向对象设计问题
# ============================================
TEST_OOP_ISSUES = '''
class UserManager:
    def __init__(self):
        self.users = []
        self.db_connection = None
        self.logger = None
        self.cache = {}
        self.config = {}
        self.session = None
    
    def add_user(self, name, email, age, phone, address):
        user = {
            'name': name,
            'email': email,
            'age': age,
            'phone': phone,
            'address': address
        }
        self.users.append(user)
        # 违反单一职责原则 - 同时做太多事情
        self.save_to_db(user)
        self.send_email(user)
        self.update_cache(user)
        self.log_action(user)
    
    def save_to_db(self, user):
        pass
    
    def send_email(self, user):
        pass
    
    def update_cache(self, user):
        pass
    
    def log_action(self, user):
        pass

# 全局变量
global_config = {}
shared_state = []
'''

# ============================================
# 测试11: 并发/线程安全问题
# ============================================
TEST_CONCURRENCY_ISSUES = '''
import threading

counter = 0

def increment():
    global counter
    for _ in range(1000000):
        counter += 1  # 非原子操作

def process_shared_data(data):
    # 竞态条件
    if data not in cache:
        cache[data] = expensive_computation(data)
    return cache[data]

cache = {}
'''

# ============================================
# 测试12: 资源泄漏
# ============================================
TEST_RESOURCE_LEAKS = '''
def read_file_bad(filepath):
    f = open(filepath, 'r')
    content = f.read()
    # 忘记关闭文件
    return content

def connect_database():
    import sqlite3
    conn = sqlite3.connect('test.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    # 忘记关闭连接
    return cursor.fetchall()
'''

# ============================================
# 测试13: 完整的Python类(综合测试)
# ============================================
TEST_COMPLETE_CLASS = '''
class ShoppingCart:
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
    
    def apply_discount(self, percentage):
        discount = self.total * (percentage / 100)
        self.total -= discount
    
    def checkout(self):
        if self.total == 0:
            return "Cart is empty"
        
        tax = self.total * 0.1
        final_total = self.total + tax
        
        receipt = f"Total: {final_total:.2f} (including tax: {tax:.2f})"
        self.items.clear()
        self.total = 0
        
        return receipt
'''

# ============================================
# 测试14: Java代码示例(多语言测试)
# ============================================
TEST_JAVA_CODE = '''
public class UserService {
    private List<User> users = new ArrayList<>();
    
    public User findUser(String username) {
        for (User user : users) {
            if (user.getUsername().equals(username)) {
                return user;
            }
        }
        return null; // 可能返回null
    }
    
    public void deleteUser(int id) {
        // 没有检查id是否存在
        users.remove(id);
    }
    
    public String formatName(String firstName, String lastName) {
        return firstName + " " + lastName; // 没有空值检查
    }
}
'''

# ============================================
# 测试15: JavaScript代码示例
# ============================================
TEST_JAVASCRIPT_CODE = '''
function fetchData(url) {
    fetch(url)
        .then(response => response.json())
        .then(data => {
            console.log(data);
        });
    // 没有错误处理
}

var globalVar = "I'm global"; // 使用var而非let/const

function processData(arr) {
    var result = [];
    for (var i = 0; i < arr.length; i++) {
        result.push(arr[i] * 2);
    }
    return result;
    // 可以使用map简化
}
'''

# ============================================
# 测试用例索引
# ============================================
TEST_CASES = {
    "simple": TEST_SIMPLE_FUNCTION,
    "bugs": TEST_WITH_BUGS,
    "smells": TEST_CODE_SMELLS,
    "security": TEST_SECURITY_ISSUES,
    "no_docs": TEST_NO_DOCS,
    "performance": TEST_PERFORMANCE_ISSUES,
    "error_handling": TEST_NO_ERROR_HANDLING,
    "naming": TEST_BAD_NAMING,
    "recursion": TEST_RECURSION_ISSUES,
    "oop": TEST_OOP_ISSUES,
    "concurrency": TEST_CONCURRENCY_ISSUES,
    "resources": TEST_RESOURCE_LEAKS,
    "complete_class": TEST_COMPLETE_CLASS,
    "java": TEST_JAVA_CODE,
    "javascript": TEST_JAVASCRIPT_CODE,
}

# ============================================
# 使用说明
# ============================================
USAGE_GUIDE = """
📚 测试用例使用指南

快速测试:
1. review <粘贴代码> - 直接粘贴任意测试用例
2. file test_cases.py - 审查整个文件

按场景测试:
- 快速审查: simple, bugs
- 深度审查: complete_class, oop
- 安全检查: security
- 风格检查: naming, no_docs
- 性能分析: performance

多语言测试:
- Python: 所有TEST_*变量
- Java: TEST_JAVA_CODE (设置 lang java)
- JavaScript: TEST_JAVASCRIPT_CODE (设置 lang javascript)

推荐测试流程:
1. mode quick -> review TEST_SIMPLE_FUNCTION
2. mode deep -> review TEST_COMPLETE_CLASS
3. mode security -> review TEST_SECURITY_ISSUES
4. mode style -> review TEST_BAD_NAMING
"""

if __name__ == "__main__":
    print(USAGE_GUIDE)
    print("\n可用的测试用例:")
    for name in TEST_CASES.keys():
        print(f"  - {name}")
