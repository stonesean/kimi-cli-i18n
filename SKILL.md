---
name: kimi-cli-i18n
description: Add Chinese language (i18n) support to Kimi Code CLI. Use when user wants to change Kimi Code CLI interface language to Chinese, or add multi-language support to the CLI. This skill patches the Kimi Code CLI source code to add a 'language' configuration option in config.toml.
---

# Kimi CLI i18n Skill

This skill adds Chinese language support to Kimi Code CLI by patching the source code.

## What This Skill Does

1. Creates an `i18n.py` module with translation dictionaries
2. Modifies `config.py` to add `language` configuration option
3. Modifies UI files to use translated text
4. Sets up the configuration file with language setting

## Supported Languages

- `en` - English (default)
- `zh` - Chinese (中文)

## Quick Usage

Run the provided script to automatically apply all patches:

```bash
python ~/.kimi/skills/kimi-cli-i18n/scripts/apply_i18n_patch.py
```

Then edit your config file to set the language:

```bash
# Add this line to ~/.kimi/config.toml
language = "zh"
```

## Manual Steps (if script fails)

### Step 1: Create i18n.py module

Create file at: `<kimi-cli-install-path>/kimi_cli/i18n.py`

See reference file: `references/i18n.py`

### Step 2: Modify config.py

Add import:
```python
from kimi_cli.i18n import Language
```

Add field to Config class:
```python
language: Language = Field(
    default=Language.EN,
    description="Interface language (en, zh)"
)
```

### Step 3: Modify app.py

Add import:
```python
from kimi_cli.i18n import set_language, t
```

Add after loading config:
```python
set_language(config.language)
```

Replace hardcoded strings with `t("key")` calls.

### Step 4: Modify shell UI

File: `<kimi-cli-install-path>/kimi_cli/ui/shell/__init__.py`

Add import:
```python
from kimi_cli.i18n import t
```

Replace all user-facing strings with translation keys.

### Step 5: Modify soul/__init__.py

Update `format_context_status` to use translated "context" label.

## Translation Keys Reference

Common translation keys:
- `welcome_title` - Welcome message
- `welcome_help` - Help text
- `info_directory` - Directory label
- `info_session` - Session label
- `info_model` - Model label
- `info_api_url` - API URL label
- `info_api_key` - API Key label
- `exit_bye` - Exit message
- `error_interrupted` - User interrupted error
- `error_llm_not_set` - LLM not configured error
- `error_auth_failed` - Authentication failed
- `error_quota_exceeded` - Quota exceeded
- `status_update_checking` - Update check message
- `status_context` - Context status label

See `references/i18n.py` for complete list.

## Testing

After applying patches:

1. Edit `~/.kimi/config.toml` and add `language = "zh"`
2. Restart Kimi Code CLI
3. You should see Chinese welcome message

## Troubleshooting

**Changes not taking effect:**
- Ensure Kimi Code CLI is fully restarted
- Check that the config file path is correct
- Verify Python cache files are cleared (`.pyc` files)

**Import errors:**
- Verify `i18n.py` is in the correct location
- Check that `config.py` imports are correct

**Translations not loading:**
- Check `language` value in config.toml (must be "zh" or "en")
- Verify `set_language()` is called in app.py after config loading
