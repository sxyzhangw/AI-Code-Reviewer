"""
AI代码审查工具 - Web界面 (Streamlit)
提供美观的图形化用户界面,支持代码审查、文件上传、报告导出等功能
"""

import streamlit as st
import sys
import os
from datetime import datetime

# 添加项目根目录到路径
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from code_reviewer import CodeReviewer

# ==================== 页面配置 ====================
st.set_page_config(
    page_title="AI代码审查工具",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== 自定义CSS样式 ====================
st.markdown("""
<style>
    /* 主标题样式 */
    .main-header {
        font-size: 3rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 0.5rem;
        font-weight: bold;
    }
    
    .sub-header {
        font-size: 1.3rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    /* 审查结果卡片 */
    .review-card {
        padding: 1.5rem;
        border-radius: 0.8rem;
        background-color: #f8f9fa;
        border-left: 5px solid #4CAF50;
        margin-bottom: 1.5rem;
    }
    
    .score-badge {
        display: inline-block;
        padding: 0.5rem 1rem;
        border-radius: 2rem;
        font-size: 1.2rem;
        font-weight: bold;
        color: white;
        margin-bottom: 1rem;
    }
    
    .score-high { background-color: #4CAF50; }
    .score-medium { background-color: #FF9800; }
    .score-low { background-color: #F44336; }
    
    /* 模式选择按钮 */
    .mode-button {
        padding: 0.8rem 1.5rem;
        border-radius: 0.5rem;
        border: 2px solid #1E88E5;
        background-color: white;
        color: #1E88E5;
        cursor: pointer;
        transition: all 0.3s;
    }
    
    .mode-button:hover {
        background-color: #1E88E5;
        color: white;
    }
    
    .mode-button.active {
        background-color: #1E88E5;
        color: white;
    }
    
    /* 统计卡片 */
    .stat-card {
        padding: 1rem;
        border-radius: 0.5rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        text-align: center;
    }
    
    .stat-number {
        font-size: 2rem;
        font-weight: bold;
    }
    
    .stat-label {
        font-size: 0.9rem;
        opacity: 0.9;
    }
    
    /* 代码编辑器 */
    .stCodeEditor {
        border-radius: 0.5rem;
        border: 2px solid #e0e0e0;
    }
</style>
""", unsafe_allow_html=True)

# ==================== 初始化Session State ====================
if 'reviewer' not in st.session_state:
    st.session_state.reviewer = CodeReviewer()

if 'review_history' not in st.session_state:
    st.session_state.review_history = []

if 'last_result' not in st.session_state:
    st.session_state.last_result = None

# ==================== 标题区域 ====================
st.markdown('<div class="main-header">🔍 AI代码审查工具</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">基于通义千问大模型的智能代码分析系统</div>', unsafe_allow_html=True)

# ==================== 侧边栏配置 ====================
with st.sidebar:
    st.header("⚙️ 审查配置")
    
    # 审查模式选择
    mode_options = {
        'quick': '🚀 快速审查',
        'deep': '🔬 深度审查',
        'security': '🔒 安全检查',
        'style': '📝 风格检查'
    }
    
    selected_mode = st.selectbox(
        "审查模式",
        options=list(mode_options.keys()),
        format_func=lambda x: mode_options[x],
        help="选择不同的审查模式和深度"
    )
    
    # 代码语言选择
    language_options = {
        'python': '🐍 Python',
        'java': '☕ Java',
        'javascript': '📜 JavaScript',
        'typescript': '📘 TypeScript',
        'cpp': '⚡ C++',
        'c': '🔧 C',
        'go': '🐹 Go',
        'ruby': '💎 Ruby',
        'php': '🐘 PHP',
        'html': '🌐 HTML',
        'css': '🎨 CSS'
    }
    
    selected_language = st.selectbox(
        "代码语言",
        options=list(language_options.keys()),
        format_func=lambda x: language_options[x]
    )
    
    st.divider()
    
    # 统计信息
    st.header("📊 统计信息")
    
    total_reviews = len(st.session_state.review_history)
    st.metric("总审查次数", total_reviews)
    
    if total_reviews > 0:
        # 计算平均评分
        scores = []
        for record in st.session_state.review_history:
            result_text = record.get('result', '')
            # 简单提取评分(实际应该更精确)
            if '评分' in result_text:
                try:
                    score_part = result_text.split('评分：')[1].split('/')[0]
                    scores.append(float(score_part))
                except:
                    pass
        
        if scores:
            avg_score = sum(scores) / len(scores)
            st.metric("平均评分", f"{avg_score:.1f}/10")
    
    # 清空历史按钮
    st.divider()
    if st.button("🗑️ 清空历史", use_container_width=True):
        st.session_state.review_history.clear()
        st.session_state.last_result = None
        st.success("历史记录已清空!")
        st.rerun()
    
    st.divider()
    
    # 功能说明
    st.header("💡 功能说明")
    st.markdown("""
    - **快速审查**: 发现主要Bug和问题
    - **深度审查**: 6维度全面分析
    - **安全检查**: 检测安全漏洞
    - **风格检查**: 代码规范性检查
    """)
    
    st.divider()
    
    # 示例代码
    st.header("📋 示例代码")
    if st.button("加载Python示例", use_container_width=True):
        st.session_state.example_code = """def calculate_average(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    return average"""
        st.rerun()
    
    if st.button("加载Java示例", use_container_width=True):
        st.session_state.example_code = """public class Calculator {
    public int add(int a, int b) {
        return a + b;
    }
}"""
        st.rerun()

# ==================== 主界面 - 标签页 ====================
tab1, tab2, tab3 = st.tabs(["📝 代码审查", "📁 文件审查", "📊 审查历史"])

# ---------- 标签页1: 代码审查 ----------
with tab1:
    st.subheader("直接输入或粘贴代码进行审查")
    
    # 代码输入区
    code_input = st.text_area(
        "请输入要审查的代码:",
        height=300,
        placeholder="在这里粘贴你的代码...",
        key="code_editor",
        value=st.session_state.get('example_code', '')
    )
    
    # 操作按钮
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        review_button = st.button(
            "🔍 开始审查", 
            type="primary", 
            use_container_width=True,
            help="点击开始代码审查"
        )
    
    with col2:
        clear_button = st.button(
            "🧹 清空", 
            use_container_width=True
        )
        if clear_button:
            st.session_state.example_code = ''
            st.rerun()
    
    with col3:
        if st.session_state.last_result:
            export_button = st.button(
                "💾 导出报告", 
                use_container_width=True
            )
    
    # 执行审查
    if review_button:
        if not code_input or not code_input.strip():
            st.error("❌ 请输入代码后再进行审查!")
        else:
            with st.spinner(f"🔄 正在进行{mode_options[selected_mode]}..."):
                try:
                    result = st.session_state.reviewer.review_code(
                        code=code_input,
                        language=selected_language,
                        mode=selected_mode
                    )
                    
                    if result['success']:
                        st.session_state.last_result = result
                        st.session_state.review_history.append({
                            'timestamp': datetime.now(),
                            'mode': selected_mode,
                            'language': selected_language,
                            'code_length': len(code_input),
                            'result': result['result']
                        })
                        st.success("✅ 审查完成!")
                        st.rerun()
                    else:
                        st.error(f"❌ 审查失败: {result['error']}")
                        
                except Exception as e:
                    st.error(f"❌ 发生错误: {str(e)}")

# ---------- 显示审查结果 ----------
if st.session_state.last_result:
    st.divider()
    st.subheader("📊 审查结果")
    
    result = st.session_state.last_result
    
    # 提取评分(简单实现)
    result_text = result.get('result', '')
    score_display = "N/A"
    score_class = "score-medium"
    
    if '评分' in result_text:
        try:
            score_part = result_text.split('评分：')[1].split('/')[0]
            score_value = float(score_part)
            score_display = f"{score_value}/10"
            
            if score_value >= 7:
                score_class = "score-high"
            elif score_value >= 5:
                score_class = "score-medium"
            else:
                score_class = "score-low"
        except:
            pass
    
    # 显示评分徽章
    st.markdown(f'<div class="review-card">', unsafe_allow_html=True)
    st.markdown(f'''
    <div style="text-align: center;">
        <span class="score-badge {score_class}">
            评分: {score_display}
        </span>
    </div>
    ''', unsafe_allow_html=True)
    
    # 显示详细结果(Markdown渲染)
    st.markdown(result_text)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # 导出选项
    st.divider()
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📄 导出为Markdown", use_container_width=True):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"review_report_{timestamp}.md"
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"# 代码审查报告\n\n")
                f.write(f"**审查时间**: {datetime.now()}\n\n")
                f.write(f"**审查模式**: {selected_mode}\n\n")
                f.write(f"**代码语言**: {selected_language}\n\n")
                f.write("---\n\n")
                f.write(result_text)
            
            st.success(f"✅ 报告已导出: {filename}")
    
    with col2:
        if st.button("📋 复制结果", use_container_width=True):
            st.code(result_text, language="markdown")
            st.success("✅ 结果已复制到剪贴板(请手动复制上方内容)")
    
    with col3:
        if st.button("🔄 重新审查", use_container_width=True):
            st.session_state.last_result = None
            st.rerun()

# ---------- 标签页2: 文件审查 ----------
with tab2:
    st.subheader("上传代码文件进行审查")
    
    uploaded_file = st.file_uploader(
        "选择代码文件",
        type=['py', 'java', 'js', 'ts', 'cpp', 'c', 'go', 'rb', 'php', 'html', 'css'],
        help="支持多种编程语言文件"
    )
    
    if uploaded_file is not None:
        # 显示文件信息
        st.info(f"📄 文件名: {uploaded_file.name}\n📏 文件大小: {uploaded_file.size} bytes")
        
        # 读取文件内容
        try:
            file_content = uploaded_file.getvalue().decode('utf-8')
            
            # 显示代码预览
            with st.expander("👁️ 预览代码", expanded=False):
                st.code(file_content, language=selected_language)
            
            # 审查按钮
            if st.button("🔍 审查此文件", type="primary", use_container_width=True):
                with st.spinner("🔄 正在审查文件..."):
                    try:
                        result = st.session_state.reviewer.review_code(
                            code=file_content,
                            language=selected_language,
                            mode=selected_mode
                        )
                        
                        if result['success']:
                            st.session_state.last_result = result
                            st.session_state.review_history.append({
                                'timestamp': datetime.now(),
                                'mode': selected_mode,
                                'language': selected_language,
                                'filename': uploaded_file.name,
                                'result': result['result']
                            })
                            st.success("✅ 文件审查完成!")
                            st.rerun()
                        else:
                            st.error(f"❌ 审查失败: {result['error']}")
                            
                    except Exception as e:
                        st.error(f"❌ 发生错误: {str(e)}")
        
        except UnicodeDecodeError:
            st.error("❌ 无法读取文件,请确保文件是UTF-8编码")

# ---------- 标签页3: 审查历史 ----------
with tab3:
    st.subheader("查看审查历史记录")
    
    if not st.session_state.review_history:
        st.info("📭 暂无审查历史,请先进行代码审查")
    else:
        # 显示历史记录数量
        st.caption(f"共 {len(st.session_state.review_history)} 条记录")
        
        # 倒序显示(最新的在前)
        for idx, record in enumerate(reversed(st.session_state.review_history)):
            timestamp = record['timestamp'].strftime("%Y-%m-%d %H:%M:%S")
            mode_name = mode_options.get(record['mode'], record['mode'])
            lang_name = language_options.get(record['language'], record['language'])
            
            with st.expander(
                f"📝 {timestamp} - {mode_name} ({lang_name})",
                expanded=(idx == 0)  # 只展开最新的一条
            ):
                st.markdown(f"**时间**: {timestamp}")
                st.markdown(f"**模式**: {mode_name}")
                st.markdown(f"**语言**: {lang_name}")
                
                if 'filename' in record:
                    st.markdown(f"**文件**: {record['filename']}")
                else:
                    st.markdown(f"**代码长度**: {record['code_length']} 字符")
                
                st.divider()
                st.markdown(record['result'])

# ==================== 页脚 ====================
st.divider()
st.markdown("""
<div style="text-align: center; color: #999; padding: 1rem;">
    <p>🔍 AI代码审查工具 v1.0 | 基于DashScope API + Streamlit</p>
    <p>作者: 计算机专业2026届本科生 | 目标: AI应用开发工程师</p>
</div>
""", unsafe_allow_html=True)
