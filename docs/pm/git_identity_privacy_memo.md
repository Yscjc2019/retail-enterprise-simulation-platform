# Git Author & Committer Identity Privacy Memo

**Date:** 2027-01-01  
**Project:** Retail Enterprise Simulation Platform  
**Reference Issue:** SEC-002 — Git Commit Identity & Privacy Audit  
**Status:** Current repository remediation completed

---

## 1. Background

在初始化个人 GitHub 仓库时，发现 Git 自动使用了电脑默认身份信息，而不是预期的 GitHub noreply 邮箱。

Git Commit 中包含两组身份信息：

- **Author**：最初编写该次变更的人。
- **Committer**：创建该次 Commit 的人。

两者都可能包含姓名和邮箱。即使 GitHub 页面没有直接展示邮箱，Commit 对象本身仍然保存这些信息。

因此，仅检查 GitHub 账号邮箱设置是不够的，还需要检查实际 Git 历史。

## 2. Git Identity Configuration

### 2.1 检查现有配置

```powershell
git config --global user.name
git config --global user.email
git config --system user.name
git config --system user.email
git config --local user.name
git config --local user.email
git config --list --show-origin
```

注意：
- `--global`：当前 Windows 用户范围。
- `--system`：整台机器的 Git 配置范围。
- `--local`：当前仓库范围。
- 当前仓库配置可以覆盖全局配置。

### 2.2 设置当前仓库身份

建议个人项目使用 GitHub 提供的 noreply 邮箱。

先从已知正确的 Commit 获取身份：

```powershell
$gitName = git show -s --format=%an <正确的CommitHash>
$gitEmail = git show -s --format=%ae <正确的CommitHash>

git config user.name "$gitName"
git config user.email "$gitEmail"
```

检查：

```powershell
git config --local user.name
git config --local user.email
```

这里不使用 `--global`，避免意外影响其他工作仓库。

## 3. Commit History Audit

### 3.1 检查完整历史

```powershell
git log --all --format="Commit: %h | Author: %an <%ae> | Committer: %cn <%ce>"
```

重点检查：
- 是否使用个人或公司真实邮箱。
- Author 与 Committer 是否一致。
- 是否存在电脑自动推断的默认用户名。
- 是否存在其他分支或标签引用旧提交。

### 3.2 检查远程历史

```powershell
git fetch origin
git log origin/main --format="Commit: %h | Author: %an <%ae> | Committer: %cn <%ce>"
```

本地历史与远程历史需要分别检查，不能只看本地最新 Commit。

## 4. Remediation Procedure

### Scenario A: Commit 尚未 Push

如果问题仅存在于本地最新一次提交：

```powershell
git commit --amend --reset-author --no-edit
```

检查：

```powershell
git log -1 --format="Commit: %h | Author: %an <%ae> | Committer: %cn <%ce>"
```

确认后正常 Push。

### Scenario B: Latest Commit 已经 Push

如果远程仓库只有个人使用，且确认没有其他协作者正在提交：

1. 设置正确的本地 Git 身份。
2. 使用 `git commit --amend --reset-author --no-edit` 修正本地最新提交。
3. 检查提交身份和内容。
4. 使用以下命令更新远程：

```powershell
git push --force-with-lease origin main
```

5. Fetch 并检查远程历史。

注意：如果需要保留多条历史提交，不能只修改最新一次 Commit。

### Scenario C: Root Commit 或多条历史需要修正

本次 Retail 项目实际采用的方法。

**Step 1 — 创建本地备份分支**

```powershell
git branch backup/before-identity-cleanup
```

**Step 2 — 指定 Git 编辑器**

Windows 环境下，如果 Vim 不熟悉，可以使用记事本：

```powershell
git config --local core.editor "notepad"
```

**Step 3 — 启动交互式 Rebase**

```powershell
git rebase -i --root
```

**Step 4 — 修改需要修正的提交指令**

例如：

```text
edit <root-commit-hash> initial project setup
pick <next-commit-hash> subsequent changes
```

将需要修正的提交从 `pick` 改为 `edit`。

**Step 5 — 修正暂停位置的 Commit**

```powershell
git commit --amend --reset-author --no-edit
```

**Step 6 — 继续 Rebase**

```powershell
git rebase --continue
```

如果有多条需要修改的提交，在每个 `edit` 暂停位置重复修正。

**Step 7 — 检查完整新历史**

```powershell
git log --graph --oneline --decorate --all
git log main -2 --format="Commit: %h | Author: %an <%ae> | Committer: %cn <%ce>"
git status -sb
```

确认每条提交的身份正确、内容保留。

**Step 8 — 更新远程分支**

确认没有其他协作者提交后：

```powershell
git push --force-with-lease origin main
```

**Step 9 — 验证远程结果**

```powershell
git fetch origin
git log origin/main -2 --format="Commit: %h | Author: %an <%ae> | Committer: %cn <%ce>"
git status -sb
```

确认本地和远程历史一致。

**Step 10 — 清理旧备份分支**

确认修复完成后：

```powershell
git branch -D backup/before-identity-cleanup
```

注意：不要在确认修复成功之前删除备份。

## 5. GitHub Privacy Settings

进入 GitHub：

**Settings → Emails**

检查：

- Keep my email addresses private
- Block command line pushes that expose my email

使用 GitHub 页面实际提供的 noreply 邮箱，不要自行猜测邮箱格式。

这些设置主要用于预防后续暴露，不能自动修复过去已经产生的 Commit。

## 6. Existing Repository Review Strategy

对于过去建立的其他个人仓库，采用分阶段处理。

### Phase 1 — Immediate Risk Reduction

- 将暂时不需要公开的个人仓库设置为 Private。
- 暂时不重写旧历史。
- 不删除仓库或提交记录。
- 不影响仍在进行的工作。

### Phase 2 — Repository Audit

逐个仓库检查：

- Public / Private 状态。
- Author / Committer。
- 是否存在个人真实邮箱或公司邮箱。
- 是否存在其他分支、标签引用旧历史。
- 是否有其他协作者或 Fork。

### Phase 3 — Remediation Planning

根据情况分类：

| 情况 | 建议处理方式 |
|---|---|
| 尚未 Push | 本地修正后再 Push |
| 已 Push，只有最新提交异常 | Amend + 安全更新远程 |
| 根提交或多条历史异常 | 备份 + Interactive Rebase 或专门的历史重写工具 |
| 多分支、多标签、多人协作 | 单独制定历史清理方案 |
| 仓库已设置 Private | 先降低暴露范围，再排期审计 |

不要直接对所有旧仓库批量执行 Force Push。

## 7. Important Limitations

将 Public 仓库改为 Private 可以降低未来的公开访问范围，但不能保证：

- 已被其他人克隆的历史副本消失。
- GitHub 缓存或旧 Commit 对象立即清除。
- 已经传播到其他 Fork 的历史自动修正。

如果工作邮箱已经公开暴露，应评估是否需要进一步处理，以及是否涉及公司邮箱安全政策。

## 8. Lessons Learned

本次实践确认：

1. Git 身份配置应在首次 Commit 之前完成。
2. Author 与 Committer 都需要检查。
3. 本地 Git 历史和远程 Git 历史必须分别检查。
4. `git commit --amend` 只修正当前最新提交，不会自动修改父提交。
5. `git rebase -i --root` 可以用于修正根提交及其他历史提交。
6. 历史重写后，Commit Hash 会发生变化。
7. 更新远程历史时优先使用 `--force-with-lease`。
8. 历史修复完成后，还需要清理指向旧历史的备份引用。

---

## 9. Current Project Audit Result

**Repository:** retail-enterprise-simulation-platform

| Item | Result |
|---|---|
| Initial root commit | b14965e |
| Latest commit | 7273377 |
| Author identity | GitHub noreply |
| Committer identity | GitHub noreply |
| Remote main | Updated |
| Local / Remote sync | Verified |
| Temporary backup branch | Deleted |
| Working tree | Clean |

**Conclusion:** Current `main` branch history has been successfully rewritten. Both commits now use the intended GitHub noreply identity.

Old Commit objects or external copies may still exist. Complete removal from every possible storage location is not guaranteed.

**Follow-up:** Review other personal repositories in a separate scheduled privacy audit. Prioritize exposure reduction first, then historical remediation.
