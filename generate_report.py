import subprocess
from datetime import datetime
from openai import OpenAI
import argparse
def get_git_logs(repo_path:str,days:int =7)->str:
    """
    获取最近N天提交的Git提交记录
    """
    since_date =(datetime.now() - datetime.timedelta(days=days)).strftime("%Y-%m-%d")
    cmd = f"git log --since=={since_date} --pretty=format:'%h -%s (%an, %ar)" 
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True,cwd=repo_path)
    return result.stdout

def generate_report(logs:str,model:str="gpt-4")->str:
    """
    使用LLM生成周报
    """
    client = OpenAI()
     
    prompt=f"""
    请根据以下Git提交记录，生成一份结构化的周报：
    提交记录：
    {logs}
    请按以下格式输出：
    ## 本周工作摘要
    - 主要工作内容概述
    
    ## 详细进展
    - 功能开发
    - Bug修复
    - 其他工作
    
    ## 下周计划
    - 基于提交趋势推测
    """
    response = client.chat.completions.create(model = model,
                                              messages=[{"role":"user","contennt":prompt}])
    return response.choices[0].message.content

def save_report(content:str,filename:str=None):
    """
    保存周报为Markdown文件
    """
    if filename is None:
        filename = f"weekly_report_{datetime.now().strftime('%Y%m%d')}.md"
    with open(filename, "w",encoding="utf-8") as f:
        f.write(content)
    return filename

def main():
    parser = argparse.ArgumentParser(description="根据Git log日志生成周报")
    parser.add_argument("repo_path", help="Git仓库路径")
    parser.add_argument("--days", type=int, default=7, help="生成周报的天数")
    parser.add_argument("--output", type=str,  help="输出文件名")
    parser.add_argument("--model", type=str, default="gpt-4", help="OpenAI模型名称")
    args = parser.parse_args()
    
    logs = get_git_logs(args.repo_path,args.days)
    report = generate_report(logs,args.model)
    filename = save_report(report,args.output)
    
    print(f"周报已生成:{filename}")
    
if __name__ == "__main__":
    main()
    
  
