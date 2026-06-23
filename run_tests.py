"""
项目4综合测试脚本
测试所有核心功能和边界情况
"""

import sys
from dotenv import load_dotenv
from rich.console import Console
from rich.table import Table
from code_reviewer import CodeReviewer
from test_cases import TEST_CASES

# 加载环境变量
load_dotenv()

console = Console()


def run_all_tests():
    """运行所有测试"""
    
    console.print("\n")
    console.print("╔" + "═"*60 + "╗", style="bold blue")
    console.print("║" + " "*15 + "项目4: AI代码审查工具 - 综合测试" + " "*12 + "║", style="bold blue")
    console.print("╚" + "═"*60 + "╝", style="bold blue")
    
    reviewer = CodeReviewer()
    results = []
    
    # 测试1: API连接
    console.print("\n[cyan]🧪 测试1: API连接[/cyan]")
    try:
        result = reviewer.review_code("print('hello')", "python", "quick")
        if result['success']:
            console.print("[green]✅ PASS[/green]")
            results.append(("API连接", "PASS"))
        else:
            console.print("[red]❌ FAIL[/red]")
            results.append(("API连接", "FAIL"))
    except Exception as e:
        console.print(f"[red]❌ FAIL: {e}[/red]")
        results.append(("API连接", "FAIL"))
    
    # 测试2: 快速审查
    console.print("\n[cyan]🧪 测试2: 快速审查模式[/cyan]")
    try:
        result = reviewer.review_code(TEST_CASES['simple'], "python", "quick")
        if result['success'] and '评分' in result.get('result', ''):
            console.print("[green]✅ PASS[/green]")
            results.append(("快速审查", "PASS"))
        else:
            console.print("[yellow]⚠️ WARN[/yellow]")
            results.append(("快速审查", "WARN"))
    except Exception as e:
        console.print(f"[red]❌ FAIL: {e}[/red]")
        results.append(("快速审查", "FAIL"))
    
    # 测试3: 深度审查
    console.print("\n[cyan]🧪 测试3: 深度审查模式[/cyan]")
    try:
        result = reviewer.review_code(TEST_CASES['complete_class'], "python", "deep")
        if result['success'] and len(result.get('result', '')) > 100:
            console.print("[green]✅ PASS[/green]")
            results.append(("深度审查", "PASS"))
        else:
            console.print("[yellow]⚠️ WARN[/yellow]")
            results.append(("深度审查", "WARN"))
    except Exception as e:
        console.print(f"[red]❌ FAIL: {e}[/red]")
        results.append(("深度审查", "FAIL"))
    
    # 测试4: 安全检查
    console.print("\n[cyan]🧪 测试4: 安全检查模式[/cyan]")
    try:
        result = reviewer.review_code(TEST_CASES['security'], "python", "security")
        if result['success']:
            console.print("[green]✅ PASS[/green]")
            results.append(("安全检查", "PASS"))
        else:
            console.print("[red]❌ FAIL[/red]")
            results.append(("安全检查", "FAIL"))
    except Exception as e:
        console.print(f"[red]❌ FAIL: {e}[/red]")
        results.append(("安全检查", "FAIL"))
    
    # 测试5: 风格检查
    console.print("\n[cyan]🧪 测试5: 风格检查模式[/cyan]")
    try:
        result = reviewer.review_code(TEST_CASES['naming'], "python", "style")
        if result['success']:
            console.print("[green]✅ PASS[/green]")
            results.append(("风格检查", "PASS"))
        else:
            console.print("[red]❌ FAIL[/red]")
            results.append(("风格检查", "FAIL"))
    except Exception as e:
        console.print(f"[red]❌ FAIL: {e}[/red]")
        results.append(("风格检查", "FAIL"))
    
    # 测试6: 空代码处理
    console.print("\n[cyan]🧪 测试6: 空代码输入处理[/cyan]")
    try:
        result = reviewer.review_code("", "python", "quick")
        if not result['success'] and '不能为空' in result.get('error', ''):
            console.print("[green]✅ PASS[/green]")
            results.append(("空代码处理", "PASS"))
        else:
            console.print("[red]❌ FAIL[/red]")
            results.append(("空代码处理", "FAIL"))
    except Exception as e:
        console.print(f"[red]❌ FAIL: {e}[/red]")
        results.append(("空代码处理", "FAIL"))
    
    # 测试7: 文件审查
    console.print("\n[cyan]🧪 测试7: 文件审查功能[/cyan]")
    try:
        result = reviewer.review_from_file("sample_codes.py", mode="quick")
        if result['success']:
            console.print("[green]✅ PASS[/green]")
            results.append(("文件审查", "PASS"))
        else:
            console.print("[red]❌ FAIL[/red]")
            results.append(("文件审查", "FAIL"))
    except Exception as e:
        console.print(f"[red]❌ FAIL: {e}[/red]")
        results.append(("文件审查", "FAIL"))
    
    # 测试8: 不存在文件处理
    console.print("\n[cyan]🧪 测试8: 不存在文件处理[/cyan]")
    try:
        result = reviewer.review_from_file("nonexistent.py", mode="quick")
        if not result['success'] and '不存在' in result.get('error', ''):
            console.print("[green]✅ PASS[/green]")
            results.append(("不存在文件处理", "PASS"))
        else:
            console.print("[red]❌ FAIL[/red]")
            results.append(("不存在文件处理", "FAIL"))
    except Exception as e:
        console.print(f"[red]❌ FAIL: {e}[/red]")
        results.append(("不存在文件处理", "FAIL"))
    
    # 测试9: 语言检测
    console.print("\n[cyan]🧪 测试9: 自动语言检测[/cyan]")
    try:
        lang = reviewer._detect_language("test.py")
        if lang == "python":
            console.print("[green]✅ PASS[/green]")
            results.append(("语言检测", "PASS"))
        else:
            console.print("[red]❌ FAIL[/red]")
            results.append(("语言检测", "FAIL"))
    except Exception as e:
        console.print(f"[red]❌ FAIL: {e}[/red]")
        results.append(("语言检测", "FAIL"))
    
    # 测试10: 历史记录
    console.print("\n[cyan]🧪 测试10: 历史记录追踪[/cyan]")
    try:
        initial_count = len(reviewer.review_history)
        reviewer.review_code("print('test')", "python", "quick")
        new_count = len(reviewer.review_history)
        if new_count > initial_count:
            console.print("[green]✅ PASS[/green]")
            results.append(("历史记录", "PASS"))
        else:
            console.print("[red]❌ FAIL[/red]")
            results.append(("历史记录", "FAIL"))
    except Exception as e:
        console.print(f"[red]❌ FAIL: {e}[/red]")
        results.append(("历史记录", "FAIL"))
    
    # 打印总结
    console.print("\n" + "="*60)
    console.print("📊 测试结果汇总", style="bold cyan")
    console.print("="*60)
    
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("测试项", style="cyan")
    table.add_column("结果", justify="center")
    
    for name, status in results:
        icon = "✅" if status == "PASS" else "⚠️" if status == "WARN" else "❌"
        color = "green" if status == "PASS" else "yellow" if status == "WARN" else "red"
        table.add_row(name, f"[{color}]{icon} {status}[/{color}]")
    
    console.print(table)
    
    passed = sum(1 for _, s in results if s == "PASS")
    warned = sum(1 for _, s in results if s == "WARN")
    failed = sum(1 for _, s in results if s == "FAIL")
    total = len(results)
    pass_rate = (passed / total * 100) if total > 0 else 0
    
    console.print("\n[bold]统计:[/bold]")
    console.print(f"  ✅ 通过: {passed}")
    console.print(f"  ⚠️ 警告: {warned}")
    console.print(f"  ❌ 失败: {failed}")
    console.print(f"  📈 通过率: {pass_rate:.1f}%")
    
    if failed == 0:
        console.print("\n[bold green]🎉 所有测试通过![/bold green]")
    else:
        console.print(f"\n[bold red]⚠️ 有{failed}个测试失败,需要修复[/bold red]")
    
    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
