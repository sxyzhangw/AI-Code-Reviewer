"""
项目4: AI代码审查工具 - 命令行交互界面
支持多种审查模式、批量处理、历史记录等功能
"""

import os
import sys
import time
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich.table import Table
from rich.markdown import Markdown
from code_reviewer import CodeReviewer

# 加载环境变量
load_dotenv()

console = Console()

class CodeReviewCLI:
    """代码审查命令行交互界面"""
    
    def __init__(self):
        self.reviewer = CodeReviewer()
        self.current_language = "python"
        self.current_mode = "quick"
        self.history = []
        self.available_modes = {
            'quick': '快速审查 - 发现主要问题',
            'deep': '深度审查 - 全面分析6个维度',
            'security': '安全检查 - 检测安全漏洞',
            'style': '风格检查 - 代码规范性'
        }
        self.available_languages = ['python', 'java', 'javascript', 'cpp', 'go', 'ruby', 'php']
        
    def display_welcome(self):
        """显示欢迎界面"""
        console.print("\n")
        console.print("╔══════════════════════════════════════════════════════════╗", style="bold blue")
        console.print("║           AI代码审查工具 - 命令行交互界面                ║", style="bold blue")
        console.print("╚══════════════════════════════════════════════════════════╝", style="bold blue")
        console.print("\n")
        
        console.print("[bold yellow]可用命令:[/bold yellow]\n")
        console.print("  [cyan]review <代码>[/cyan]          - 审查代码片段")
        console.print("  [cyan]file <文件路径>[/cyan]        - 审查文件中的代码")
        console.print("  [cyan]batch[/cyan]                  - 批量审查模式")
        console.print("  [cyan]mode <模式>[/cyan]            - 切换审查模式")
        console.print("  [cyan]lang <语言>[/cyan]            - 设置代码语言")
        console.print("  [cyan]stream[/cyan]                 - 流式输出开关")
        console.print("  [cyan]history[/cyan]                - 查看审查历史")
        console.print("  [cyan]stats[/cyan]                  - 查看统计信息")
        console.print("  [cyan]clear[/cyan]                  - 清空历史")
        console.print("  [cyan]help[/cyan]                   - 显示帮助")
        console.print("  [cyan]exit[/cyan]                   - 退出程序")
        console.print("\n")
        
        console.print("[bold yellow]当前设置:[/bold yellow]")
        console.print(f"  • 审查模式: [green]{self.current_mode}[/green] ({self.available_modes[self.current_mode]})")
        console.print(f"  • 代码语言: [green]{self.current_language}[/green]")
        console.print(f"  • 流式输出: [green]{'开启' if self.reviewer.stream_mode else '关闭'}[/green]")
        console.print("\n")
    
    def display_help(self):
        """显示帮助信息"""
        console.print("\n[bold cyan]=== 帮助信息 ===[/bold cyan]\n")
        
        console.print("[bold]审查模式说明:[/bold]")
        for mode, desc in self.available_modes.items():
            marker = "►" if mode == self.current_mode else " "
            console.print(f"  {marker} {mode}: {desc}")
        
        console.print("\n[bold]支持的编程语言:[/bold]")
        for lang in self.available_languages:
            marker = "►" if lang == self.current_language else " "
            console.print(f"  {marker} {lang}")
        
        console.print("\n[bold]使用示例:[/bold]")
        console.print("  [green]review def add(a, b): return a + b[/green]  # 审查代码")
        console.print("  [green]file script.py[/green]                      # 审查文件")
        console.print("  [green]mode deep[/green]                           # 切换到深度审查")
        console.print("  [green]lang java[/green]                           # 设置语言为Java")
        console.print("  [green]stream on[/green]                           # 开启流式输出")
        console.print("\n")
    
    def review_code(self, code: str):
        """审查代码"""
        if not code.strip():
            console.print("[red]请输入要审查的代码![/red]")
            return
        
        console.print(f"\n[cyan]正在使用 {self.current_mode} 模式审查 {self.current_language} 代码...[/cyan]\n")
        
        # 执行审查
        result = self.reviewer.review_code(
            code=code,
            language=self.current_language,
            mode=self.current_mode
        )
        
        if result['success']:
            # 显示结果
            console.print("\n" + "="*60)
            console.print("[bold green]✅ 审查结果[/bold green]")
            console.print("="*60 + "\n")
            console.print(Markdown(result['result']))
            console.print("="*60 + "\n")
            
            # 保存到历史
            self.history.append({
                'timestamp': datetime.now(),
                'type': 'code',
                'mode': self.current_mode,
                'language': self.current_language,
                'code_preview': code[:50] + ('...' if len(code) > 50 else ''),
                'result': result['result']
            })
        else:
            console.print(f"[red]❌ 审查失败: {result['error']}[/red]")
    
    def review_file(self, filepath: str):
        """审查文件"""
        if not os.path.exists(filepath):
            console.print(f"[red]文件不存在: {filepath}[/red]")
            return
        
        console.print(f"\n[cyan]正在审查文件: {filepath}[/cyan]")
        console.print(f"[cyan]审查模式: {self.current_mode}[/cyan]\n")
        
        result = self.reviewer.review_from_file(
            filepath=filepath,
            language=self.current_language,
            mode=self.current_mode
        )
        
        if result['success']:
            console.print("\n" + "="*60)
            console.print(f"[bold green]✅ 文件审查结果: {filepath}[/bold green]")
            console.print("="*60 + "\n")
            console.print(Markdown(result['result']))
            console.print("="*60 + "\n")
            
            # 保存到历史
            self.history.append({
                'timestamp': datetime.now(),
                'type': 'file',
                'mode': self.current_mode,
                'filepath': filepath,
                'result': result['result']
            })
        else:
            console.print(f"[red]❌ 审查失败: {result['error']}[/red]")
    
    def batch_review(self):
        """批量审查模式"""
        console.print("\n[bold cyan]=== 批量审查模式 ===[/bold cyan]")
        console.print("[yellow]输入文件路径(每行一个,空行结束)[/yellow]\n")
        
        files = []
        while True:
            filepath = Prompt.ask("文件路径")
            if not filepath:
                break
            
            if os.path.exists(filepath):
                files.append(filepath)
                console.print(f"[green]✓ 已添加: {filepath}[/green]")
            else:
                console.print(f"[red]✗ 文件不存在: {filepath}[/red]")
        
        if not files:
            console.print("[yellow]没有文件需要审查[/yellow]")
            return
        
        console.print(f"\n[bold]开始批量审查 {len(files)} 个文件...[/bold]\n")
        
        results = self.reviewer.batch_review(
            filepaths=files,
            mode=self.current_mode,
            delay=1.0
        )
        
        # 显示汇总结果
        console.print("\n" + "="*60)
        console.print("[bold]批量审查汇总[/bold]")
        console.print("="*60 + "\n")
        
        for i, result in enumerate(results):
            filepath = result.get('filepath', f'文件{i+1}')
            if result['success']:
                console.print(f"[green]✓ {filepath}[/green]")
                # 显示评分(如果能从结果中提取)
                if '评分' in result['result']:
                    import re
                    match = re.search(r'评分[:：]\s*(\d+)/10', result['result'])
                    if match:
                        score = match.group(1)
                        console.print(f"   评分: {score}/10")
            else:
                console.print(f"[red] {filepath}: {result['error']}[/red]")
        
        console.print("\n" + "="*60 + "\n")
        
        # 保存到历史
        self.history.append({
            'timestamp': datetime.now(),
            'type': 'batch',
            'mode': self.current_mode,
            'files': [r.get('filepath', 'unknown') for r in results],
            'results': results
        })
    
    def show_history(self):
        """显示审查历史"""
        if not self.history:
            console.print("[yellow]暂无审查历史[/yellow]")
            return
        
        console.print("\n[bold cyan]=== 审查历史 ===[/bold cyan]\n")
        
        # 创建表格
        table = Table(show_header=True, header_style="bold cyan")
        table.add_column("#", style="dim")
        table.add_column("时间", style="cyan")
        table.add_column("类型", style="green")
        table.add_column("模式", style="magenta")
        table.add_column("内容", style="white")
        
        for i, entry in enumerate(reversed(self.history[-10:]), 1):
            time_str = entry['timestamp'].strftime("%H:%M:%S")
            
            if entry['type'] == 'code':
                content = entry.get('code_preview', '代码')
            elif entry['type'] == 'file':
                content = entry.get('filepath', '文件')
            else:
                content = f"{len(entry.get('files', []))}个文件"
            
            table.add_row(
                str(i),
                time_str,
                entry['type'],
                entry['mode'],
                content
            )
        
        console.print(table)
        console.print(f"\n总计: {len(self.history)} 次审查\n")
    
    def show_stats(self):
        """显示统计信息"""
        if not self.history:
            console.print("[yellow]暂无统计数据[/yellow]")
            return
        
        console.print("\n[bold cyan]=== 统计信息 ===[/bold cyan]\n")
        
        total = len(self.history)
        by_type = {}
        by_mode = {}
        
        for entry in self.history:
            # 按类型统计
            entry_type = entry['type']
            by_type[entry_type] = by_type.get(entry_type, 0) + 1
            
            # 按模式统计
            mode = entry['mode']
            by_mode[mode] = by_mode.get(mode, 0) + 1
        
        console.print(f"[bold]总审查次数:[/bold] {total}\n")
        
        console.print("[bold]按类型统计:[/bold]")
        for type_name, count in by_type.items():
            bar = "█" * count
            console.print(f"  {type_name:10} {bar} ({count})")
        
        console.print("\n[bold]按模式统计:[/bold]")
        for mode, count in by_mode.items():
            bar = "█" * count
            desc = self.available_modes.get(mode, mode)
            console.print(f"  {mode:10} {bar} ({count}) - {desc}")
        
        console.print("\n")
    
    def switch_mode(self, mode: str):
        """切换审查模式"""
        if mode not in self.available_modes:
            console.print(f"[red]无效的模式: {mode}[/red]")
            console.print(f"可用模式: {', '.join(self.available_modes.keys())}")
            return
        
        self.current_mode = mode
        console.print(f"[green]✓ 已切换到 {mode} 模式[/green]")
        console.print(f"  {self.available_modes[mode]}\n")
    
    def switch_language(self, lang: str):
        """切换代码语言"""
        if lang.lower() not in self.available_languages:
            console.print(f"[red]不支持的语言: {lang}[/red]")
            console.print(f"支持的语言: {', '.join(self.available_languages)}")
            return
        
        self.current_language = lang.lower()
        console.print(f"[green]✓ 代码语言已设置为 {self.current_language}[/green]\n")
    
    def toggle_stream(self, enable: str):
        """切换流式输出"""
        if enable.lower() in ['on', 'yes', 'y', '开启', '1']:
            self.reviewer.stream_mode = True
            console.print("[green]✓ 流式输出已开启[/green]\n")
        elif enable.lower() in ['off', 'no', 'n', '关闭', '0']:
            self.reviewer.stream_mode = False
            console.print("[yellow]✓ 流式输出已关闭[/yellow]\n")
        else:
            console.print("[red]请使用 'on' 或 'off'[/red]\n")
    
    def run(self):
        """运行CLI"""
        self.display_welcome()
        
        while True:
            try:
                user_input = Prompt.ask("[bold cyan]代码审查>[/bold cyan]")
                
                if not user_input.strip():
                    continue
                
                parts = user_input.strip().split(maxsplit=1)
                command = parts[0].lower()
                args = parts[1] if len(parts) > 1 else None
                
                # 处理命令
                if command in ['exit', 'quit', 'q']:
                    console.print("[yellow]感谢使用,再见![/yellow]")
                    break
                
                elif command == 'help':
                    self.display_help()
                
                elif command == 'review':
                    if args:
                        self.review_code(args)
                    else:
                        console.print("[red]请提供要审查的代码[/red]")
                
                elif command == 'file':
                    if args:
                        self.review_file(args)
                    else:
                        console.print("[red]请提供文件路径[/red]")
                
                elif command == 'batch':
                    self.batch_review()
                
                elif command == 'mode':
                    if args:
                        self.switch_mode(args)
                    else:
                        console.print(f"[yellow]当前模式: {self.current_mode}[/yellow]")
                        console.print(f"可用模式: {', '.join(self.available_modes.keys())}")
                
                elif command == 'lang':
                    if args:
                        self.switch_language(args)
                    else:
                        console.print(f"[yellow]当前语言: {self.current_language}[/yellow]")
                
                elif command == 'stream':
                    if args:
                        self.toggle_stream(args)
                    else:
                        status = "开启" if self.reviewer.stream_mode else "关闭"
                        console.print(f"[yellow]流式输出: {status}[/yellow]")
                
                elif command == 'history':
                    self.show_history()
                
                elif command == 'stats':
                    self.show_stats()
                
                elif command == 'clear':
                    self.history = []
                    console.print("[green]✓ 历史已清空[/green]\n")
                
                else:
                    # 默认当作代码审查
                    console.print(f"[cyan]识别为代码审查: {command[:50]}...[/cyan]\n")
                    self.review_code(user_input)
                
            except KeyboardInterrupt:
                console.print("\n[yellow]中断操作[/yellow]")
            except Exception as e:
                console.print(f"[red]错误: {e}[/red]")


def main():
    """主函数"""
    # 检查API密钥
    api_key = os.getenv("DASHSCOPE_API_KEY")
    if not api_key:
        console.print("[red]错误: 未配置DASHSCOPE_API_KEY环境变量[/red]")
        console.print("请在.env文件中配置API密钥")
        sys.exit(1)
    
    # 运行CLI
    cli = CodeReviewCLI()
    cli.run()


if __name__ == "__main__":
    main()
