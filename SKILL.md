# Skill Maintenance Skill

用于维护和更新 OpenClaw skills。

## 功能

- 更新 skill（git pull）
- 编辑 skill 文件
- 提交更改（git commit）
- 推送到远程（git push）

## 使用方法

### 更新并编辑 Skill

```bash
python scripts/skill_maintainer.py update --skill-path "~/Documents/project/lucky/skills/todolist"
```

### 提交并推送更改

```bash
python scripts/skill_maintainer.py commit --skill-path "~/Documents/project/lucky/skills/todolist" --message "更新说明"
```

### 完整流程（更新 + 编辑 + 提交 + 推送）

```bash
python scripts/skill_maintainer.py maintain --skill-path "~/Documents/project/lucky/skills/todolist" --message "更新说明"
```

## 提示词

当用户想要维护 skill 时，使用此 skill。

流程：
1. 先执行 `git pull` 更新远程更改
2. 根据用户需求编辑文件
3. 执行 `git add` 暂存更改
4. 执行 `git commit` 提交
5. 执行 `git push` 推送到远程
