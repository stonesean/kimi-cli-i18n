# Kimi CLI i18n

[English](#english) | [中文](#中文)

---

## English

Add Chinese language (i18n) support to [Kimi Code CLI](https://github.com/MoonshotAI/kimi-cli).

### Features

- 🌏 Chinese/English bilingual interface
- 🔄 Hot switch language in config
- 🔧 Non-intrusive patching to source code
- 📝 Comprehensive translation coverage

### Quick Start

```bash
# Apply i18n patch
python ~/.kimi/skills/kimi-cli-i18n/scripts/apply_i18n_patch.py

# Set language to Chinese
echo 'language = "zh"' >> ~/.kimi/config.toml

# Restart Kimi CLI
```

### Supported Languages

| Code | Language |
|------|----------|
| `en` | English (default) |
| `zh` | Chinese (中文) |

### Documentation

- [Detailed Documentation](SKILL.md) - Full usage and manual steps
- [Quick Start Guide](QUICKSTART.md) - Quick reference in Chinese

### License

[MIT License](LICENSE)

---

## 中文

为 [Kimi Code CLI](https://github.com/MoonshotAI/kimi-cli) 添加中文语言（国际化）支持。

### 特性

- 🌏 中英双语界面
- 🔄 配置文件中热切换语言
- 🔧 对源代码非侵入式补丁
- 📝 全面的翻译覆盖

### 快速开始

```bash
# 应用国际化补丁
python ~/.kimi/skills/kimi-cli-i18n/scripts/apply_i18n_patch.py

# 设置语言为中文
echo 'language = "zh"' >> ~/.kimi/config.toml

# 重启 Kimi CLI
```

### 支持的语言

| 代码 | 语言 |
|------|------|
| `en` | 英文（默认） |
| `zh` | 中文 |

### 文档

- [详细文档](SKILL.md) - 完整使用说明和手动步骤
- [快速开始指南](QUICKSTART.md) - 中文快速参考

### 许可证

[MIT 许可证](LICENSE)
