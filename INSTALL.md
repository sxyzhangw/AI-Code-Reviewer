# 环境配置指南

## 📋 前置要求

- Python 3.8 或更高版本
- DashScope API Key（阿里云通义千问）

## 🔧 安装步骤

### 1. 创建虚拟环境（推荐）

```bash
# Windows PowerShell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置API密钥

#### 方式一：使用.env文件（推荐）

1. 复制示例配置文件：
```bash
copy .env.example .env
```

2. 编辑 `.env` 文件，填入你的API密钥：
```
DASHSCOPE_API_KEY=sk-你的实际API密钥
```

#### 方式二：设置环境变量

**Windows PowerShell:**
```powershell
$env:DASHSCOPE_API_KEY="sk-你的实际API密钥"
```

### 4. 获取DashScope API Key

1. 访问 https://dashscope.console.aliyun.com/
2. 使用阿里云账号登录
3. 左侧菜单 → API-KEY管理
4. 点击"创建新的API-KEY"
5. 复制密钥（sk-开头）

### 5. 验证安装

运行测试脚本：
```bash
python test_api.py
```

如果看到 "✅ API连接成功！" 的提示，说明配置正确。
