"""
AI代码审查器核心模块
基于DashScope API实现智能代码审查
"""

import os
import time
from dotenv import load_dotenv
import dashscope
from dashscope import Generation
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from utils.review_prompts import get_review_prompt

# 加载环境变量
load_dotenv()

# 初始化Rich控制台
console = Console()


class CodeReviewer:
    """AI代码审查器类"""
    
    def __init__(self, model="qwen-plus", temperature=0.3):
        """
        初始化代码审查器
        
        Args:
            model: 使用的AI模型
            temperature: 创造性参数（审查用较低值）
        """
        self.model = model
        self.temperature = temperature
        self.api_key = os.getenv("DASHSCOPE_API_KEY")
        
        if not self.api_key:
            raise ValueError("未找到DASHSCOPE_API_KEY环境变量，请先配置API密钥")
        
        dashscope.api_key = self.api_key
        self.review_history = []
        self.stream_mode = False  # 流式输出模式开关
    
    def review_code(self, code, language="python", mode="quick", max_retries=3):
        """
        审查代码
        
        Args:
            code: 要审查的代码
            language: 代码语言 (python, java, javascript等)
            mode: 审查模式 ('quick', 'deep', 'security', 'style')
            max_retries: 最大重试次数
        
        Returns:
            审查结果字典
        """
        # 输入验证
        if not code or not code.strip():
            return {
                'success': False,
                'error': '代码不能为空'
            }
        
        # 获取Prompt
        try:
            prompt = get_review_prompt(
                mode,
                language=language,
                code=code
            )
        except ValueError as e:
            return {
                'success': False,
                'error': str(e)
            }
        
        # 调用API（带重试机制）
        for attempt in range(1, max_retries + 1):
            try:
                console.print(f"[cyan] 正在进行{self._get_mode_name(mode)}审查...[/cyan]")
                
                response = Generation.call(
                    model=self.model,
                    messages=[{"role": "user", "content": prompt}],
                    temperature=self.temperature,
                    max_tokens=3000
                )
                
                if response.status_code == 200:
                    result = response.output.text
                    
                    # 保存到历史
                    review_record = {
                        'timestamp': time.time(),
                        'language': language,
                        'mode': mode,
                        'result': result
                    }
                    self.review_history.append(review_record)
                    
                    return {
                        'success': True,
                        'result': result,
                        'mode': mode,
                        'language': language
                    }
                else:
                    console.print(f"[yellow]️ API返回错误: {response.code} - {response.message}[/yellow]")
                    if attempt < max_retries:
                        time.sleep(2)
                        continue
                    else:
                        return {
                            'success': False,
                            'error': f"API错误: {response.code} - {response.message}"
                        }
                        
            except Exception as e:
                console.print(f"[red]❌ 第{attempt}次尝试失败: {str(e)}[/red]")
                if attempt < max_retries:
                    time.sleep(2)
                    continue
                else:
                    return {
                        'success': False,
                        'error': str(e)
                    }
        
        return {
            'success': False,
            'error': '达到最大重试次数'
        }
    
    def review_from_file(self, filepath, language=None, mode="quick"):
        """
        从文件读取代码并审查
        
        Args:
            filepath: 代码文件路径
            language: 代码语言（自动检测如果为None）
            mode: 审查模式
        
        Returns:
            审查结果
        """
        try:
            # 读取文件
            with open(filepath, 'r', encoding='utf-8') as f:
                code = f.read()
            
            # 自动检测语言
            if language is None:
                language = self._detect_language(filepath)
            
            # 执行审查
            return self.review_code(code, language, mode)
            
        except FileNotFoundError:
            return {
                'success': False,
                'error': f'文件不存在: {filepath}'
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def batch_review(self, filepaths, mode="quick", delay=1.0):
        """
        批量审查多个文件
        
        Args:
            filepaths: 文件路径列表
            mode: 审查模式
            delay: 每次请求间隔（秒）
        
        Returns:
            审查结果列表
        """
        results = []
        
        for i, filepath in enumerate(filepaths):
            console.print(f"\n[yellow] 审查文件 {i+1}/{len(filepaths)}: {filepath}[/yellow]")
            
            result = self.review_from_file(filepath, mode=mode)
            result['filepath'] = filepath
            results.append(result)
            
            # 延迟避免API限流
            if i < len(filepaths) - 1:
                time.sleep(delay)
        
        return results
    
    def display_result(self, result):
        """
        美化显示审查结果
        
        Args:
            result: 审查结果字典
        """
        if not result['success']:
            console.print(Panel(
                f"[red]❌ {result['error']}[/red]",
                title="审查失败",
                border_style="red"
            ))
            return
        
        # 显示结果
        console.print("\n")
        console.print(Panel(
            Markdown(result['result']),
            title=f"✅ 审查完成 - {self._get_mode_name(result['mode'])}模式",
            border_style="green"
        ))
        console.print("\n")
    
    def get_history(self, limit=10):
        """
        获取审查历史
        
        Args:
            limit: 返回的最近记录数
        
        Returns:
            历史记录列表
        """
        return self.review_history[-limit:]
    
    def clear_history(self):
        """清空审查历史"""
        self.review_history = []
    
    def _get_mode_name(self, mode):
        """获取审查模式的中文名称"""
        mode_names = {
            'quick': '快速',
            'deep': '深度',
            'security': '安全',
            'style': '风格'
        }
        return mode_names.get(mode, mode)
    
    def _detect_language(self, filepath):
        """
        根据文件扩展名自动检测编程语言
        
        Args:
            filepath: 文件路径
        
        Returns:
            语言名称
        """
        ext_map = {
            '.py': 'python',
            '.js': 'javascript',
            '.ts': 'typescript',
            '.java': 'java',
            '.cpp': 'cpp',
            '.c': 'c',
            '.cs': 'csharp',
            '.go': 'go',
            '.rb': 'ruby',
            '.php': 'php',
            '.html': 'html',
            '.css': 'css',
        }
        
        ext = os.path.splitext(filepath)[1].lower()
        return ext_map.get(ext, 'unknown')


def quick_review(code, language="python", mode="quick"):
    """
    快速审查函数（便捷接口）
    
    Args:
        code: 代码字符串
        language: 代码语言
        mode: 审查模式
    
    Returns:
        审查结果
    """
    reviewer = CodeReviewer()
    return reviewer.review_code(code, language, mode)


if __name__ == "__main__":
    # 演示用法
    console.print("[bold blue]=== AI代码审查器演示 ===[/bold blue]\n")
    
    # 示例代码
    sample_code = """
def calculate_average(numbers):
    total = 0
    for num in numbers:
        total = total + num
    return total / len(numbers)

# 测试
nums = [1, 2, 3, 4, 5]
print(calculate_average(nums))
"""
    
    # 创建审查器
    reviewer = CodeReviewer()
    
    # 快速审查
    console.print("[bold]示例1: 快速审查[/bold]\n")
    result = reviewer.review_code(sample_code, "python", "quick")
    reviewer.display_result(result)
