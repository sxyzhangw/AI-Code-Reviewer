"""
Step 3: 多种审查模式演示
演示快速审查、深度审查、安全检查、风格检查四种模式
"""

import os
import time
from dotenv import load_dotenv
from rich.console import Console
from rich.prompt import Prompt
from code_reviewer import CodeReviewer
from sample_codes import PYTHON_EXAMPLE, JAVASCRIPT_EXAMPLE, JAVA_EXAMPLE, NEEDS_IMPROVEMENT

# 加载环境变量
load_dotenv()

console = Console()

def demo_quick_review():
    """演示快速审查模式"""
    console.print("\n" + "="*60)
    console.print("示例1: 快速审查模式 (Quick Review)", style="bold cyan")
    console.print("="*60)
    
    console.print("\n[bold]审查代码:[/bold]")
    console.print(NEEDS_IMPROVEMENT, style="yellow")
    
    reviewer = CodeReviewer()
    result = reviewer.review_code(NEEDS_IMPROVEMENT, "python", "quick")
    reviewer.display_result(result)
    
    input("\n按Enter继续...")

def demo_deep_review():
    """演示深度审查模式"""
    console.print("\n" + "="*60)
    console.print("示例2: 深度审查模式 (Deep Review)", style="bold magenta")
    console.print("="*60)
    
    console.print("\n[bold]审查代码:[/bold]")
    console.print(PYTHON_EXAMPLE, style="yellow")
    
    reviewer = CodeReviewer()
    result = reviewer.review_code(PYTHON_EXAMPLE, "python", "deep")
    reviewer.display_result(result)
    
    input("\n按Enter继续...")

def demo_security_review():
    """演示安全检查模式"""
    console.print("\n" + "="*60)
    console.print("示例3: 安全检查模式 (Security Review)", style="bold red")
    console.print("="*60)
    
    console.print("\n[bold]审查代码:[/bold]")
    console.print(JAVA_EXAMPLE, style="yellow")
    
    reviewer = CodeReviewer()
    result = reviewer.review_code(JAVA_EXAMPLE, "java", "security")
    reviewer.display_result(result)
    
    input("\n按Enter继续...")

def demo_style_review():
    """演示风格检查模式"""
    console.print("\n" + "="*60)
    console.print("示例4: 风格检查模式 (Style Review)", style="bold green")
    console.print("="*60)
    
    console.print("\n[bold]审查代码:[/bold]")
    console.print(JAVASCRIPT_EXAMPLE, style="yellow")
    
    reviewer = CodeReviewer()
    result = reviewer.review_code(JAVASCRIPT_EXAMPLE, "javascript", "style")
    reviewer.display_result(result)
    
    input("\n按Enter继续...")

def demo_file_review():
    """演示从文件审查代码"""
    console.print("\n" + "="*60)
    console.print("示例5: 从文件审查代码", style="bold blue")
    console.print("="*60)
    
    # 使用自身的代码作为示例
    filepath = "code_reviewer.py"
    
    if os.path.exists(filepath):
        console.print(f"\n[bold]审查文件:[/bold] {filepath}")
        
        reviewer = CodeReviewer()
        result = reviewer.review_from_file(filepath, mode="quick")
        reviewer.display_result(result)
    else:
        console.print(f"[red]文件不存在: {filepath}[/red]")
    
    input("\n按Enter继续...")

def main():
    """主函数"""
    console.print("\n")
    console.print("╔══════════════════════════════════════════════════════════╗", style="bold blue")
    console.print("║          项目4: AI代码审查工具 - 多种审查模式演示        ║", style="bold blue")
    console.print("╚══════════════════════════════════════════════════════════╝", style="bold blue")
    
    console.print("\n[bold]本演示将展示四种审查模式:[/bold]")
    console.print("  1. 🔍 快速审查 - 快速发现主要问题")
    console.print("  2. 🔬 深度审查 - 全面分析代码质量")
    console.print("  3. 🔒 安全检查 - 检测安全漏洞")
    console.print("  4. 📝 风格检查 - 检查代码规范")
    console.print("  5. 📁 文件审查 - 从文件读取代码审查")
    
    console.print("\n[bold yellow]💡 知识点:[/bold yellow]")
    console.print("  • 不同审查模式使用不同的Prompt模板")
    console.print("  • 快速模式适合日常开发,深度模式适合代码审核")
    console.print("  • 安全模式专注于漏洞检测")
    console.print("  • 风格模式帮助团队保持代码规范一致")
    
    input("\n按Enter开始演示...")
    
    # 运行所有演示
    demo_quick_review()
    demo_deep_review()
    demo_security_review()
    demo_style_review()
    demo_file_review()
    
    # 总结
    console.print("\n" + "="*60)
    console.print("✅ 所有演示完成!", style="bold green")
    console.print("="*60)
    
    console.print("\n[bold]📚 学习总结:[/bold]")
    console.print("  1. 四种审查模式各有用途,根据场景选择")
    console.print("  2. 通过不同Prompt模板实现不同审查深度")
    console.print("  3. 支持代码字符串和文件两种方式")
    console.print("  4. 使用Rich库美化输出,提升可读性")
    
    console.print("\n[bold]🎯 下一步:[/bold]")
    console.print("  • 学习Step 4: 错误处理和流式输出")
    console.print("  • 学习Step 5: 命令行交互界面")

if __name__ == "__main__":
    main()
