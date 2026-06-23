# AI代码审查工具

> 基于DashScope API的智能代码审查系统,支持4种审查模式、多语言检测和CLI交互界面

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![DashScope](https://img.shields.io/badge/DashScope-API-green.svg)](https://dashscope.aliyun.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📖 项目简介

AI代码审查工具是一个基于阿里云通义千问大模型的智能代码分析系统,能够自动检测代码中的Bug、安全漏洞、性能问题和风格规范,并提供详细的改进建议。

### ✨ 核心特性

- 🎯 **4种审查模式** - 快速审查、深度审查、安全检查、风格检查
- 🌍 **多语言支持** - Python、Java、JavaScript、C++等10+编程语言
- 💻 **CLI交互界面** - 完整的命令行工具,支持批量处理和历史记录
- ⚡ **流式输出** - 实时显示审查进度,提升用户体验
- 🔄 **重试机制** - 网络错误自动重试,保证稳定性
- 📊 **统计追踪** - 记录审查历史,生成质量报告
- ✅ **100%测试通过** - 完善的单元测试覆盖

---

## 🚀 快速开始

### 环境要求

- Python 3.7+
- DashScope API密钥(免费获取)

### 安装步骤

1. **克隆项目**
```bash
git clone https://gitee.com/sxyz-zsx/ai-code-reviewer.git
cd ai-code-reviewer
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **配置API密钥**
```bash
cp .env.example .env
# 编辑.env文件,填入你的DASHSCOPE_API_KEY
```

4. **测试连接**
```bash
python test_api.py
```

5. **启动CLI**
```bash
python cli.py
```

---

## 📋 使用指南

### CLI命令速查

```bash
# 启动交互式界面
python cli.py

# 在CLI中输入以下命令:

# 审查代码片段
review def hello(): print("hello")

# 审查文件
file sample_codes.py

# 切换审查模式
mode quick      # 快速审查(默认)
mode deep       # 深度审查
mode security   # 安全检查
mode style      # 风格检查

# 设置代码语言
lang python     # Python(默认)
lang java       # Java
lang javascript # JavaScript

# 查看统计和历史
stats           # 查看统计信息
history         # 查看审查历史

# 其他功能
stream          # 切换流式输出
batch           # 批量审查模式
clear           # 清空历史
help            # 显示帮助
exit            # 退出程序
```

### Python API调用

```python
from code_reviewer import CodeReviewer

# 创建审查器
reviewer = CodeReviewer()

# 快速审查
result = reviewer.review_code(
    code="def hello(): print('hello')",
    language="python",
    mode="quick"
)

# 显示结果
reviewer.display_result(result)

# 从文件审查
result = reviewer.review_from_file("main.py", mode="deep")

# 批量审查
codes = [
    ("print('hello')", "python"),
    ("x = 1 + 2", "python"),
]
results = reviewer.batch_review(codes)
```

---

## 🎯 审查模式详解

### 1. 快速审查 (Quick Review)
- **适用场景**: 日常开发、快速迭代
- **审查重点**: 明显Bug、代码异味、基本安全问题
- **响应时间**: ~3秒
- **输出长度**: 简短精炼

**示例:**
```
评分: 7/10

发现的问题:
1. 缺少输入验证 - 第2行
   - 建议: 添加参数类型检查
```

### 2. 深度审查 (Deep Review)
- **适用场景**: 代码重构、重要模块审查
- **审查维度**: 
  - 代码质量
  - 功能正确性
  - 性能优化
  - 安全性
  - 可测试性
  - 设计模式
- **响应时间**: ~10秒
- **输出长度**: 详细全面

**示例:**
```
评分: 6/10

### 代码质量 (7/10)
- 变量命名清晰
- 函数职责单一

### 性能优化 (5/10)
- 存在O(n²)复杂度算法
- 建议使用集合优化查找

### 安全性 (8/10)
- 无明显安全漏洞
```

### 3. 安全检查 (Security Review)
- **适用场景**: 安全审计、上线前检查
- **检测项**:
  - SQL注入
  - XSS攻击
  - CSRF漏洞
  - 路径遍历
  - 硬编码密钥
- **响应时间**: ~5秒

**示例:**
```
评分: 3/10 ⚠️ 严重安全问题

发现的漏洞:
1. SQL注入 - 第5行
   - 风险等级: 高危
   - 建议: 使用参数化查询
```

### 4. 风格检查 (Style Review)
- **适用场景**: 代码规范化、团队协作
- **检查标准**:
  - Python: PEP 8
  - Java: Google Java Style
  - JavaScript: Airbnb Style
- **响应时间**: ~4秒

**示例:**
```
评分: 5/10

规范性问题:
1. 变量命名不规范 - 第1行
   - 当前: fn, a, b
   - 建议: calculate_sum, num1, num2
```

---

## 📁 项目结构

```
project4-code-reviewer/
├── cli.py                      # CLI交互界面
├── code_reviewer.py            # 核心审查器
├── sample_codes.py             # 示例代码
├── test_cases.py               # 测试用例集合
├── run_tests.py                # 综合测试脚本
├── step3_review_modes.py       # 多模式演示
├── step4_error_handling.py     # 错误处理演示
├── utils/
│   ├── __init__.py
│   └── review_prompts.py       # Prompt模板
├── .env                        # API密钥配置
├── .env.example                # 配置示例
├── .gitignore                  # Git忽略配置
├── requirements.txt            # 依赖包列表
├── INSTALL.md                  # 安装指南
├── CLI_USAGE.md                # CLI使用手册
├── TEST_CODE_SNIPPETS.md       # 测试代码片段
├── MANUAL_TEST_GUIDE.md        # 手动测试指南
├── OPTIMIZATION_SUGGESTIONS.md # 优化建议
└── README.md                   # 项目说明(本文件)
```

---

## 🧪 测试

### 运行综合测试
```bash
python run_tests.py
```

**测试结果:**
```
✅ 通过: 10/10
📈 通过率: 100.0%
🎉 所有测试通过!
```

### 测试覆盖范围

- ✅ API连接测试
- ✅ 快速审查模式
- ✅ 深度审查模式
- ✅ 安全检查模式
- ✅ 风格检查模式
- ✅ 空代码输入处理
- ✅ 文件审查功能
- ✅ 不存在文件处理
- ✅ 自动语言检测
- ✅ 历史记录追踪

---

## 💡 学习要点

### 1. Prompt工程

本项目展示了如何通过不同的Prompt模板实现多样化的AI行为:

```python
# 快速审查Prompt - 简洁规则
QUICK_REVIEW_PROMPT = """
审查重点:
1. 明显的bug和错误
2. 代码异味
...
"""

# 深度审查Prompt - 多维度分析
DEEP_REVIEW_PROMPT = """
请从以下6个维度分析:
1. 代码质量
2. 功能正确性
...
"""
```

### 2. 工程化实践

- **模块化设计**: Prompt模板独立管理
- **错误处理**: 重试机制、输入验证
- **用户体验**: Rich库美化输出、流式响应
- **可扩展性**: 轻松添加新审查模式

### 3. API调用最佳实践

```python
# 带重试机制的API调用
for attempt in range(1, max_retries + 1):
    try:
        response = Generation.call(...)
        if response.status_code == 200:
            return response.output.text
    except Exception as e:
        if attempt < max_retries:
            time.sleep(2)
            continue
```

---

## 🔧 技术栈

- **AI模型**: DashScope API (通义千问 qwen-plus)
- **Python库**:
  - `dashscope` - API调用
  - `python-dotenv` - 环境变量管理
  - `rich` - 终端美化输出
- **开发工具**: Git, Gitee

---

## 📊 性能指标

| 指标 | 数值 |
|------|------|
| 快速审查响应时间 | ~3秒 |
| 深度审查响应时间 | ~10秒 |
| 安全检查响应时间 | ~5秒 |
| 风格检查响应时间 | ~4秒 |
| 测试通过率 | 100% |
| 支持语言数量 | 10+ |

---

## 🛣️ 未来规划

### 短期优化
- [ ] 报告导出功能(MD/HTML/JSON)
- [ ] 更多测试用例
- [ ] 完善错误提示

### 中期优化
- [ ] 缓存机制
- [ ] 自定义规则配置
- [ ] 单元测试框架

### 长期优化
- [ ] Web界面(Streamlit)
- [ ] 代码自动修复建议
- [ ] 异步并行处理

详见 [OPTIMIZATION_SUGGESTIONS.md](OPTIMIZATION_SUGGESTIONS.md)

---

## 👨‍💻 作者信息

- **作者**: 计算机专业2026届本科生
- **目标**: AI应用开发工程师
- **邮箱**: zhangshengxyz@163.com
- **Gitee**: https://gitee.com/sxyz-zsx

---

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

---

## 🙏 致谢

- 阿里云DashScope团队提供强大的API服务
- Rich库开发者提供优秀的终端UI工具
- 开源社区提供的最佳实践参考

---

## 📞 联系方式

如有问题或建议,欢迎:
- 提交Issue
- 发送邮件至: zhangshengxyz@163.com
- 访问Gitee仓库

---

**⭐ 如果这个项目对你有帮助,请给一个Star!**
