"""
项目4 CLI界面自动化测试脚本
测试所有命令的功能完整性
"""

import subprocess
import time
import sys

def test_cli_commands():
    """测试CLI的各项功能"""
    
    print("="*60)
    print("🧪 开始CLI自动化测试")
    print("="*60)
    
    # 启动CLI进程
    proc = subprocess.Popen(
        [sys.executable, "cli.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding='utf-8'
    )
    
    # 定义测试命令序列
    test_commands = [
        ("help", "显示帮助"),
        ("mode deep", "切换到深度审查模式"),
        ("lang java", "设置语言为Java"),
        ("review def hello(): pass", "审查简单代码"),
        ("stats", "查看统计信息"),
        ("history", "查看历史记录"),
        ("stream", "切换流式输出"),
        ("clear", "清空历史"),
        ("exit", "退出程序"),
    ]
    
    results = []
    
    for command, description in test_commands:
        print(f"\n📝 测试: {description}")
        print(f"   命令: {command}")
        
        try:
            # 发送命令
            proc.stdin.write(command + "\n")
            proc.stdin.flush()
            
            # 等待响应
            time.sleep(2)
            
            # 读取输出
            output = proc.stdout.readline()
            if output:
                print(f"   ✅ 响应正常")
                results.append((command, "PASS"))
            else:
                print(f"   ⚠️ 无响应")
                results.append((command, "WARN"))
                
        except Exception as e:
            print(f"   ❌ 错误: {str(e)}")
            results.append((command, "FAIL"))
    
    # 关闭进程
    proc.terminate()
    
    # 打印测试结果汇总
    print("\n" + "="*60)
    print("📊 测试结果汇总")
    print("="*60)
    
    for command, status in results:
        icon = "✅" if status == "PASS" else "⚠️" if status == "WARN" else "❌"
        print(f"{icon} {command}: {status}")
    
    # 统计
    passed = sum(1 for _, s in results if s == "PASS")
    total = len(results)
    print(f"\n通过率: {passed}/{total} ({passed/total*100:.1f}%)")
    
    return passed == total


def test_file_review():
    """测试文件审查功能"""
    
    print("\n" + "="*60)
    print("📁 测试文件审查功能")
    print("="*60)
    
    proc = subprocess.Popen(
        [sys.executable, "cli.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding='utf-8'
    )
    
    # 测试审查sample_codes.py文件
    commands = [
        "file sample_codes.py",
        "exit"
    ]
    
    for cmd in commands:
        print(f"\n执行: {cmd}")
        proc.stdin.write(cmd + "\n")
        proc.stdin.flush()
        time.sleep(3)
    
    proc.terminate()
    print("✅ 文件审查测试完成")


def test_batch_mode():
    """测试批量审查模式"""
    
    print("\n" + "="*60)
    print("🔄 测试批量审查模式")
    print("="*60)
    
    proc = subprocess.Popen(
        [sys.executable, "cli.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding='utf-8'
    )
    
    # 进入批量模式并审查多个文件
    commands = [
        "batch",
        "sample_codes.py",
        "",  # 空行结束批量模式
        "exit"
    ]
    
    for cmd in commands:
        print(f"\n执行: '{cmd}'")
        proc.stdin.write(cmd + "\n")
        proc.stdin.flush()
        time.sleep(2)
    
    proc.terminate()
    print("✅ 批量模式测试完成")


if __name__ == "__main__":
    print("🚀 AI代码审查工具 - CLI自动化测试套件\n")
    
    # 运行所有测试
    test_cli_commands()
    test_file_review()
    test_batch_mode()
    
    print("\n" + "="*60)
    print("🎉 所有测试完成!")
    print("="*60)
