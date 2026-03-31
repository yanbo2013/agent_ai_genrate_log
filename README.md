# 周报生成器

一个从 Git 提交记录自动生成结构化周报的工具。

## 安装

```bash
pip install -r requirements.txt
```
## 使用
1.设置openai API key：
临时生效
```bash
export OPENAI_API_KEY="<YOUR_DASHSCOPE_API_KEY>"
export OPENAI_BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1"
```
永久生效
```bash
printf '\nexport OPENAI_API_KEY="<YOUR_DASHSCOPE_API_KEY>"\nexport OPENAI_BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1"\n' >> ~/.zshrc
source ~/.zshrc
```
验证是否生效
```bash
python3 -c "import os; print('OPENAI_API_KEY:', 'SET' if os.getenv('OPENAI_API_KEY') else 'NOT_SET'); print('OPENAI_BASE_URL:', os.getenv('OPENAI_BASE_URL') or 'NOT_SET')"
```

```bash
python generate_report.py --repo /path/to/repo --days 7 --output weekly_report_20260331.md
参数说明
--repo: Git 仓库路径（默认当前目录）
--days: 回顾天数（默认 7 天）
--output: 输出文件名（默认 weekly_report_YYYYMMDD.md）
--model: 使用的 LLM 模型（默认 gpt-4）
```
## 示例
```bash
python generate_report.py --repo ~/projects/myproject --days 5 --output my_weekly_report.md
```
---

### ✅ 步骤 5：编写 `example_usage.sh`

```bash
#!/bin/bash

# 示例用法
python generate_report.py \
  --repo ~/projects/myproject \
  --days 7 \
  --output weekly_report_20260331.md