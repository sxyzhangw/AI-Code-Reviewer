# CLI 快速测试命令清单

## 🚀 一键复制粘贴测试

在终端运行 `python cli.py` 后,依次输入以下命令进行测试:

### 基础功能测试
```
help
mode deep
lang java
review def hello(): print("hello")
stats
history
exit
```

### 高级功能测试
```
stream
mode security
file sample_codes.py
clear
batch
sample_codes.py

exit
```

### 错误处理测试
```
invalid_command
mode invalid
file nonexistent.py
exit
```

---

## 💡 测试要点

1. **每个命令都应该有响应** - 无卡顿、无报错
2. **模式切换应该即时生效** - 下次审查使用新模式
3. **审查结果应该格式美观** - Rich库正确渲染Markdown
4. **错误提示应该友好** - 告诉用户哪里错了,如何修正

---

## ✅ 通过标准

- [ ] 所有命令都能正常执行
- [ ] 无Python异常或错误
- [ ] API调用成功(需要网络连接)
- [ ] 输出格式清晰美观
- [ ] 退出程序干净利落

---

**完成测试后告诉我结果!** 🎯
