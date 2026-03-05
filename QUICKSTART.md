# Kimi CLI i18n - 快速开始

为 Kimi Code CLI 添加中文语言支持。

## 快速使用

### 方法 1：使用自动化脚本（推荐）

```bash
python ~/.kimi/skills/kimi-cli-i18n/scripts/apply_i18n_patch.py
```

然后重启 Kimi Code CLI 即可看到中文界面。

### 方法 2：手动应用

1. 复制 `references/i18n.py` 到 Kimi CLI 安装目录下的 `kimi_cli/` 文件夹
2. 修改 `config.py` 添加 `language` 配置项
3. 修改 `app.py` 和 `ui/shell/__init__.py` 使用翻译文本
4. 在 `~/.kimi/config.toml` 中添加 `language = "zh"`

详细步骤见 `SKILL.md`。

## 在其他电脑上使用

1. 复制 `kimi-cli-i18n.skill` 文件到新电脑
2. 解压到 `~/.kimi/skills/` 目录：
   ```bash
   unzip kimi-cli-i18n.skill -d ~/.kimi/skills/
   ```
3. 运行安装脚本：
   ```bash
   python ~/.kimi/skills/kimi-cli-i18n/scripts/apply_i18n_patch.py
   ```

## 切换语言

编辑 `~/.kimi/config.toml`：

```toml
# 中文
language = "zh"

# 英文
language = "en"
```

重启 Kimi Code CLI 生效。
