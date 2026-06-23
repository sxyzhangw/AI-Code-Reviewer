"""
Step 4: 错误处理和流式输出演示
学习生产级应用的错误处理策略和用户体验优化
"""

import os
import time
from dotenv import load_dotenv
import dashscope
from dashscope import Generation
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.progress import Progress, SpinnerColumn, TextColumn
from code_reviewer import CodeReviewer
from sample_codes import PYTHON_EXAMPLE

# 加载环境变量
load_dotenv()

console = Console()


def demo_retry_mechanism():
    """演示1: 重试机制"""
    console.print("\n" + "="*60)
    console.print("示例1: 重试机制 (Retry Mechanism)", style="bold cyan")
    console.print("="*60)
    
    console.print("\n[bold yellow]场景:[/bold yellow] 网络不稳定或API临时故障时自动重试")
    
    console.print("\n[bold]核心代码:[/bold]")
    code = '''
def call_with_retry(prompt, max_retries=3):
    """带重试机制的API调用"""
    for attempt in range(1, max_retries + 1):
        try:
            response = Generation.call(
                model="qwen-plus",
                messages=[{"role": "user", "content": prompt}]
            )
            
            if response.status_code == 200:
                return response.output.text
            else:
                console.print(f"[yellow]第{attempt}次尝试失败,等待重试...[/yellow]")
                time.sleep(2)  # 等待后重试
                
        except Exception as e:
            console.print(f"[red]第{attempt}次尝试异常: {e}[/red]")
            if attempt < max_retries:
                time.sleep(2)
            else:
                return None
    
    return None
'''
    console.print(code, style="green")
    
    console.print("\n[bold cyan]💡 关键点:[/bold cyan]")
    console.print("  • 最多重试3次,避免无限循环")
    console.print("  • 每次重试间隔2秒,给服务器恢复时间")
    console.print("  • 捕获异常,处理网络错误")
    console.print("  • 返回None表示最终失败")
    
    console.print("\n[bold yellow]实际测试:[/bold yellow]")
    
    # 模拟正常情况
    console.print("\n测试正常审查...")
    reviewer = CodeReviewer()
    result = reviewer.review_code(
        "def hello():\n    print('Hello')",
        "python",
        "quick"
    )
    
    if result['success']:
        console.print("[green]✅ 审查成功(第1次尝试)[/green]")
    else:
        console.print(f"[red]❌ 审查失败: {result['error']}[/red]")


def demo_input_validation():
    """演示2: 输入验证"""
    console.print("\n" + "="*60)
    console.print("示例2: 输入验证 (Input Validation)", style="bold magenta")
    console.print("="*60)
    
    console.print("\n[bold yellow]场景:[/bold yellow] 提前拦截无效请求,避免浪费API配额")
    
    console.print("\n[bold]核心代码:[/bold]")
    code = '''
def safe_review(code, language="python"):
    """安全的代码审查 - 包含输入验证"""
    
    # 验证1: 空输入检查
    if not code or not code.strip():
        return {'success': False, 'error': '代码不能为空'}
    
    # 验证2: 类型检查
    if not isinstance(code, str):
        return {'success': False, 'error': '代码必须是字符串类型'}
    
    # 验证3: 长度检查
    if len(code) > 10000:
        return {'success': False, 'error': '代码过长,请分段审查'}
    
    # 验证4: 语言支持检查
    supported_languages = ['python', 'java', 'javascript', 'cpp', 'go']
    if language.lower() not in supported_languages:
        return {'success': False, 'error': f'不支持的语言: {language}'}
    
    # 验证通过,执行审查
    return reviewer.review_code(code, language)
'''
    console.print(code, style="green")
    
    console.print("\n[bold cyan]💡 关键点:[/bold cyan]")
    console.print("  • 空输入检查 - 避免无意义请求")
    console.print("  • 类型检查 - 防止类型错误")
    console.print("  • 长度限制 - 避免超长文本浪费配额")
    console.print("  • 语言验证 - 提前发现不支持的语言")
    
    console.print("\n[bold yellow]实际测试:[/bold yellow]")
    
    reviewer = CodeReviewer()
    
    # 测试1: 空代码
    console.print("\n测试1: 空代码")
    result = reviewer.review_code("", "python")
    console.print(f"  结果: {'✅' if result['success'] else '❌'} {result.get('error', '成功')}")
    
    # 测试2: 正常代码
    console.print("\n测试2: 正常代码")
    result = reviewer.review_code("print('Hello')", "python", "quick")
    console.print(f"  结果: {'✅' if result['success'] else ''}")


def demo_graceful_degradation():
    """演示3: 优雅降级"""
    console.print("\n" + "="*60)
    console.print("示例3: 优雅降级 (Graceful Degradation)", style="bold red")
    console.print("="*60)
    
    console.print("\n[bold yellow]场景:[/bold yellow] 主模型失败时自动切换到备用模型")
    
    console.print("\n[bold]核心代码:[/bold]")
    code = '''
def review_with_fallback(code, language="python"):
    """带降级策略的代码审查"""
    
    # 优先使用高质量模型
    models = ["qwen-max", "qwen-plus", "qwen-turbo"]
    
    for model in models:
        try:
            console.print(f"[cyan]尝试使用 {model}...[/cyan]")
            
            response = Generation.call(
                model=model,
                messages=[{"role": "user", "content": prompt}]
            )
            
            if response.status_code == 200:
                console.print(f"[green]✅ 使用 {model} 成功[/green]")
                return response.output.text
                
        except Exception as e:
            console.print(f"[yellow]⚠️ {model} 失败: {e}[/yellow]")
            continue
    
    # 所有模型都失败
    return None
'''
    console.print(code, style="green")
    
    console.print("\n[bold cyan] 关键点:[/bold cyan]")
    console.print("  • 模型优先级: qwen-max > qwen-plus > qwen-turbo")
    console.print("  • 逐个尝试,失败后自动切换")
    console.print("  • 提高系统可用性")
    console.print("  • 用户感知不到故障")
    
    console.print("\n[bold yellow]模型对比:[/bold yellow]")
    console.print("  • qwen-max: 最智能,但可能限流")
    console.print("  • qwen-plus: 平衡性能和可用性")
    console.print("  • qwen-turbo: 最快,适合简单任务")


def demo_streaming_output():
    """演示4: 流式输出"""
    console.print("\n" + "="*60)
    console.print("示例4: 流式输出 (Streaming Output)", style="bold green")
    console.print("="*60)
    
    console.print("\n[bold yellow]场景:[/bold yellow] 长文本生成时提供实时反馈,提升用户体验")
    
    console.print("\n[bold]对比:[/bold]")
    console.print("\n普通模式 (stream=False):")
    console.print("  ⏳ 等待生成完成... (3秒)")
    console.print("  ✅ 一次性输出全部内容")
    
    console.print("\n流式模式 (stream=True):")
    console.print("  📝 正在生成...")
    console.print("  📝 字... 逐... 渐... 显... 示...")
    console.print("  ✅ 实时反馈,体验更好")
    
    console.print("\n[bold]核心代码:[/bold]")
    code = '''
def review_with_streaming(code, language="python"):
    """流式输出的代码审查"""
    
    prompt = get_review_prompt('quick', language=language, code=code)
    
    # 关键: 设置 stream=True
    response = Generation.call(
        model="qwen-plus",
        messages=[{"role": "user", "content": prompt}],
        stream=True  # ← 启用流式输出
    )
    
    # 流式输出处理
    # ️ 注意: 流式模式返回Generator,没有status_code属性
    console.print("\n[bold cyan]审查结果:[/bold cyan]\n")
    
    try:
        for chunk in response:
            # 逐字输出
            console.print(chunk.output.text, end="", style="white")
            
        console.print("\n")
        
    except Exception as e:
        console.print(f"\n[red]流式输出失败: {e}[/red]")
'''
    console.print(code, style="green")
    
    console.print("\n[bold cyan] 关键点:[/bold cyan]")
    console.print("  • stream=True 启用流式输出")
    console.print("  • 返回Generator对象,不是Response")
    console.print("  • 直接迭代chunk,无需检查status_code")
    console.print("  • 用try-except捕获异常")
    
    console.print("\n[bold yellow]⚠️ 重要区别:[/bold yellow]")
    console.print("\n普通模式:")
    console.print("  response = Generation.call(stream=False)")
    console.print("  if response.status_code == 200:  # ← 检查状态码")
    console.print("      print(response.output.text)")
    
    console.print("\n流式模式:")
    console.print("  response = Generation.call(stream=True)")
    console.print("  for chunk in response:  # ← 直接迭代")
    console.print("      print(chunk.output.text, end='')")


def demo_production_ready():
    """演示5: 生产级完整示例"""
    console.print("\n" + "="*60)
    console.print("示例5: 生产级完整示例", style="bold blue")
    console.print("="*60)
    
    console.print("\n[bold yellow]整合所有技术:[/bold yellow]")
    
    code = '''
class ProductionCodeReviewer:
    """生产级代码审查器"""
    
    def __init__(self):
        self.api_key = os.getenv("DASHSCOPE_API_KEY")
        self.max_retries = 3
        self.fallback_models = ["qwen-max", "qwen-plus", "qwen-turbo"]
    
    def review(self, code, language="python", mode="quick", stream=False):
        """完整的审查流程"""
        
        # 1. 输入验证
        if not self._validate_input(code, language):
            return {'success': False, 'error': '输入验证失败'}
        
        # 2. 获取Prompt
        prompt = get_review_prompt(mode, language=language, code=code)
        
        # 3. 带重试和降级的API调用
        for attempt in range(1, self.max_retries + 1):
            for model in self.fallback_models:
                try:
                    if stream:
                        return self._streaming_review(prompt, model)
                    else:
                        return self._normal_review(prompt, model)
                        
                except Exception as e:
                    if attempt == self.max_retries:
                        return {'success': False, 'error': str(e)}
                    time.sleep(2)
        
        return {'success': False, 'error': '达到最大重试次数'}
    
    def _validate_input(self, code, language):
        """输入验证"""
        if not code or not code.strip():
            return False
        if len(code) > 10000:
            return False
        return True
    
    def _streaming_review(self, prompt, model):
        """流式审查"""
        response = Generation.call(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            stream=True
        )
        
        result = []
        for chunk in response:
            result.append(chunk.output.text)
        
        return {'success': True, 'result': ''.join(result)}
    
    def _normal_review(self, prompt, model):
        """普通审查"""
        response = Generation.call(
            model=model,
            messages=[{"role": "user", "content": prompt}]
        )
        
        if response.status_code == 200:
            return {'success': True, 'result': response.output.text}
        else:
            raise Exception(f"API错误: {response.code}")
'''
    console.print(code, style="green")
    
    console.print("\n[bold cyan] 生产级特性:[/bold cyan]")
    console.print("  ✅ 输入验证 - 提前拦截无效请求")
    console.print("  ✅ 重试机制 - 处理临时故障")
    console.print("  ✅ 优雅降级 - 多模型备选")
    console.print("  ✅ 流式输出 - 提升用户体验")
    console.print("  ✅ 错误处理 - 完整的异常捕获")


def main():
    """主函数"""
    console.print("\n")
    console.print("╔══════════════════════════════════════════════════════════╗", style="bold blue")
    console.print("║     项目4: AI代码审查工具 - Step 4 错误处理与流式输出    ║", style="bold blue")
    console.print("╚══════════════════════════════════════════════════════════╝", style="bold blue")
    
    console.print("\n[bold]本演示将展示5个关键技能:[/bold]")
    console.print("  1. 🔄 重试机制 - 网络错误自动重试")
    console.print("  2. ✅ 输入验证 - 提前拦截无效请求")
    console.print("  3. ⬇️ 优雅降级 - 主模型失败时切换备用")
    console.print("  4. 📝 流式输出 - 长文本实时反馈")
    console.print("  5. 🏭 生产级示例 - 整合所有技术")
    
    console.print("\n[bold yellow]💡 为什么这些技能重要?[/bold yellow]")
    console.print("  • 面试时面试官会问: '你的系统如何处理API失败?'")
    console.print("  • 生产环境必须有完整的错误处理")
    console.print("  • 流式输出提升用户体验")
    
    input("\n按Enter开始演示...")
    
    # 运行所有演示
    demo_retry_mechanism()
    demo_input_validation()
    demo_graceful_degradation()
    demo_streaming_output()
    demo_production_ready()
    
    # 总结
    console.print("\n" + "="*60)
    console.print("✅ 所有演示完成!", style="bold green")
    console.print("="*60)
    
    console.print("\n[bold]📚 学习总结:[/bold]")
    console.print("  1. 重试机制处理网络不稳定")
    console.print("  2. 输入验证避免无效请求")
    console.print("  3. 优雅降级提高系统可用性")
    console.print("  4. 流式输出改善用户体验")
    console.print("  5. 生产级代码需要完整的错误处理")
    
    console.print("\n[bold]🎯 面试要点:[/bold]")
    console.print("  • 我的系统实现了三重保障:")
    console.print("    1. 输入验证 - 提前发现问题")
    console.print("    2. 重试机制 - 处理临时故障")
    console.print("    3. 优雅降级 - 确保服务可用")
    
    console.print("\n[bold]🚀 下一步:[/bold]")
    console.print("  • Step 5: 命令行交互界面")

if __name__ == "__main__":
    main()
