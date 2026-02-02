#!/usr/bin/env python3
"""
Skill Maintenance Tool

功能：
- 更新 skill（git pull）
- 编辑 skill 文件
- 提交更改（git commit）
- 推送到远程（git push）
"""

import os
import sys
import argparse
import subprocess
from pathlib import Path


def run_git(cwd: str, *args) -> tuple:
    """执行 git 命令"""
    try:
        result = subprocess.run(
            ["git"] + list(args),
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=30
        )
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)


def update_skill(skill_path: str) -> bool:
    """更新 skill（git pull）"""
    print(f"\n📥 更新 skill: {skill_path}")
    
    success, stdout, stderr = run_git(skill_path, "pull", "origin", "main")
    
    if success:
        print("✅ 更新成功")
        return True
    else:
        print(f"⚠️ 更新失败或无需更新: {stderr[:100]}")
        return True  # 失败也继续


def commit_and_push(skill_path: str, message: str) -> bool:
    """提交并推送"""
    print(f"\n📦 提交并推送: {skill_path}")
    
    # git add
    success, _, _ = run_git(skill_path, "add", "-A")
    if not success:
        print("❌ git add 失败")
        return False
    
    # git commit
    success, stdout, stderr = run_git(skill_path, "commit", "-m", message)
    if not success:
        print(f"❌ git commit 失败: {stderr[:200]}")
        return False
    print("✅ 提交成功")
    
    # git push
    success, stdout, stderr = run_git(skill_path, "push", "origin", "main")
    if not success:
        print(f"❌ git push 失败: {stderr[:200]}")
        return False
    print("✅ 推送成功")
    
    return True


def get_skill_name(skill_path: str) -> str:
    """获取 skill 名称"""
    return Path(skill_path).name


def maintain_skill(skill_path: str, message: str) -> bool:
    """完整维护流程：更新 + 编辑 + 提交 + 推送"""
    skill_name = get_skill_name(skill_path)
    
    print(f"\n🔧 开始维护 skill: {skill_name}")
    
    # 1. 更新
    update_skill(skill_path)
    
    # 2. 提示用户编辑
    print(f"\n📝 请编辑文件，编辑完成后输入 'done' 继续")
    input("按回车键继续...")
    
    # 3. 提交并推送
    if message:
        commit_msg = f"{skill_name}: {message}"
    else:
        commit_msg = f"Update: {skill_name}"
    
    return commit_and_push(skill_path, commit_msg)


def main():
    parser = argparse.ArgumentParser(description="Skill Maintenance Tool")
    parser.add_argument("command", choices=["update", "commit", "maintain"],
                        help="命令: update=更新, commit=提交推送, maintain=完整流程")
    
    parser.add_argument("--skill-path", "-p", required=True, help="Skill 路径")
    parser.add_argument("--message", "-m", help="提交信息")
    
    args = parser.parse_args()
    
    skill_path = os.path.expanduser(args.skill_path)
    
    if not os.path.exists(skill_path):
        print(f"❌ 路径不存在: {skill_path}")
        sys.exit(1)
    
    if args.command == "update":
        update_skill(skill_path)
    elif args.command == "commit":
        if not args.message:
            print("❌ commit 命令需要 --message 参数")
            sys.exit(1)
        commit_and_push(skill_path, args.message)
    elif args.command == "maintain":
        maintain_skill(skill_path, args.message)


if __name__ == "__main__":
    main()
