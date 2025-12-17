#!/usr/bin/env python3

import subprocess
import sys
from datetime import datetime

def run_cmd(cmd):
    """运行命令并返回是否成功"""
    try:
        subprocess.run(cmd, shell=True, check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 命令执行失败: {e}")
        return False

def main():
    print("🚀 开始自动Git推送流程...\n")

    # 1. 检查是否有未提交的更改
    print("1. 检查仓库状态...")
    result = subprocess.run("git status --porcelain", shell=True, capture_output=True, text=True)
    if not result.stdout.strip():
        print("📭 工作区是干净的，没有需要提交的更改。")
        return

    # 2. 添加所有更改
    print("2. 添加所有更改到暂存区 (git add .)...")
    if not run_cmd("git add ."):
        return

    # 3. 获取提交信息
    print("\n3. 请输入本次提交的说明（直接按Enter将使用默认信息）：")
    commit_msg = input().strip()
    if not commit_msg:
        commit_msg = f"自动提交: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        print(f"   使用默认信息: {commit_msg}")

    # 4. 执行提交
    print(f"4. 执行提交 (git commit -m \"{commit_msg}\")...")
    if not run_cmd(f'git commit -m "{commit_msg}"'):
        return

    # 5. 推送到远程 (这里以 'master' 分支为例，请根据你的分支名修改)
    remote_branch = "master"  # 如果使用 'main' 分支，请修改此处
    print(f"5. 推送更改到 origin/{remote_branch}...")
    if run_cmd(f"git push origin {remote_branch}"):
        print(f"\n✅ 所有步骤完成！更改已成功推送到远程仓库。")
    else:
        print("\n⚠️  推送失败，请检查网络连接或远程仓库设置。")

if __name__ == "__main__":
    main()