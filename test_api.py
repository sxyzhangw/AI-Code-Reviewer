"""
API连接测试脚本
用于验证DashScope API配置是否正确
"""

import os
from dotenv import load_dotenv
import dashscope
from dashscope import Generation

# 加载环境变量
load_dotenv()

def test_api_connection():
    """测试DashScope API连接"""
    
    # 检查API密钥是否配置
    api_key = os.getenv("DASHSCOPE_API_KEY")
    if not api_key:
        print("❌ 错误：未找到DASHSCOPE_API_KEY环境变量")
        print("请在.env文件中配置你的API密钥")
        return False
    
    try:
        # 设置API密钥
        dashscope.api_key = api_key
        
        # 发送一个简单的测试请求
        print("🔄 正在测试API连接...")
        response = Generation.call(
            model="qwen-plus",
            messages=[
                {"role": "user", "content": "Say 'Hello, API is working!'"}
            ],
            max_tokens=20
        )
        
        # 获取响应内容
        if response.status_code == 200:
            result = response.output.text
            print(f"✅ API连接成功！")
            print(f"📝 AI回复: {result}")
            print(f"\n💡 提示：你现在可以开始开发代码审查工具了！")
            return True
        else:
            print(f"❌ API返回错误: {response.code} - {response.message}")
            return False
        
    except Exception as e:
        print(f"❌ API连接失败: {str(e)}")
        print("\n可能的原因：")
        print("1. API密钥不正确或已过期")
        print("2. 网络连接问题")
        print("3. API配额已用完")
        print("\n请检查你的API密钥配置并重试。")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("DashScope API 连接测试")
    print("=" * 50)
    test_api_connection()
