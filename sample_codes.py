"""
示例代码 - 用于测试代码审查功能
包含一些常见的问题供审查
"""

# 示例1: 有问题的Python代码
PYTHON_EXAMPLE = """
def process_data(data):
    result = []
    for i in range(len(data)):
        if data[i] > 0:
            result.append(data[i] * 2)
        else:
            result.append(0)
    return result

password = "admin123"
conn = sqlite3.connect('database.db')
cursor = conn.cursor()
cursor.execute("SELECT * FROM users WHERE name = '" + user_input + "'")
"""

# 示例2: JavaScript示例
JAVASCRIPT_EXAMPLE = """
function validateEmail(email) {
    var re = /^(([^<>()\[\]\\.,;:\s@"]+(\.[^<>()\[\]\\.,;:\s@"]+)*)|(".+"))@((\[[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\])|(([a-zA-Z\-0-9]+\.)+[a-zA-Z]{2,}))$/;
    return re.test(String(email).toLowerCase());
}

var x = document.getElementById("myDIV");
x.style.display = "none";

localStorage.setItem('password', '123456');
"""

# 示例3: Java示例
JAVA_EXAMPLE = """
public class UserManager {
    public User getUser(String username) {
        String sql = "SELECT * FROM users WHERE username = '" + username + "'";
        Statement stmt = connection.createStatement();
        ResultSet rs = stmt.executeQuery(sql);
        return new User(rs.getString("username"), rs.getString("password"));
    }
    
    public void deleteUser(int userId) {
        String sql = "DELETE FROM users WHERE id = " + userId;
        connection.createStatement().executeUpdate(sql);
    }
}
"""

# 示例4: 需要改进的代码
NEEDS_IMPROVEMENT = """
# 这个函数有多个问题需要审查
def calculate_discount(price, discount_type):
    if discount_type == 1:
        return price * 0.9
    elif discount_type == 2:
        return price * 0.8
    elif discount_type == 3:
        return price * 0.7
    
    x = price
    y = discount_type
    z = calculate_discount(x, y)
    return z

data = [1,2,3,4,5]
result = []
for item in data:
    if item > 3:
        result.append(item)
"""

if __name__ == "__main__":
    print("示例代码文件")
    print("\n这些代码包含一些常见问题:")
    print("1. SQL注入风险")
    print("2. 硬编码密码")
    print("3. 代码异味")
    print("4. 缺少错误处理")
    print("\n使用 code_reviewer.py 来审查这些代码!")
