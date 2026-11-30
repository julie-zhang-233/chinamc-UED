# ChinaAMC UED 团队技能

## UI设计交付自检

适用于 Figma 中的 APP 和小程序设计。先收集需求背景，再检查流程完整性、交互状态和视觉一致性，并把问题标到对应画板。查看原生标注时可切换 Figma Dev Mode。

## 安装与更新

成员需要此私有仓库的读取权限。首次安装到本机 Codex：

```bash
git clone https://github.com/julie-zhang-233/chinamc-UED.git
mkdir -p "$HOME/.agents/skills"
cp -R chinamc-UED/skills/figma-ui-preflight "$HOME/.agents/skills/"
```

更新时在首次执行克隆命令的同一目录运行：

```bash
git -C chinamc-UED pull --ff-only
cp -R chinamc-UED/skills/figma-ui-preflight "$HOME/.agents/skills/"
```

也可以从 GitHub 下载 ZIP，解压后将完整的 `skills/figma-ui-preflight` 文件夹放入本机技能目录。通过 `$figma-ui-preflight` 调用技能。使用 ChatGPT 的团队成员可通过技能管理入口导入该文件夹的 ZIP（压缩包内应包含 `SKILL.md` 及配套文件）。执行完整 Figma 检查需要连接 Figma 并取得设计文件访问权限。添加标注还需要写入权限。

## 发布维护

团队成员从本仓库的默认分支获取当前版本。维护者更新个人技能后，将相同变更发布到此仓库的 `skills/figma-ui-preflight/`。个人技能编辑器中的保存操作需要另行发布。

## UI 还原度走查

将 [ui-fidelity-review](skills/ui-fidelity-review) 整个目录复制到本机 `~/.agents/skills/`，更新时先拉取仓库再复制。生成 HTML 需要 Python 3 和 Pillow。

调用示例：`$ui-fidelity-review 图 1 是截图，图 2 是设计稿。忽略文案和数据差异，生成可编辑 HTML 走查单。` 复核后勾选「确认给开发」并导出已确认项。
