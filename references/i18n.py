"""Internationalization (i18n) support for Kimi Code CLI."""

from __future__ import annotations

from enum import Enum
from typing import Any


class Language(str, Enum):
    """Supported languages."""

    EN = "en"
    ZH = "zh"


# Default translations (English)
DEFAULT_TRANSLATIONS: dict[str, str] = {
    # Welcome messages
    "welcome_title": "Welcome to Kimi Code CLI!",
    "welcome_help": "Send /help for help information.",
    "welcome_tip": "Tip",
    "welcome_webui_tip": "Kimi Code Web UI, a GUI version of Kimi Code, is now in technical preview.\n     Type /web to switch, or next time run `kimi web` directly.",
    "welcome_new_version": "New version available: {version}. Please run `uv tool upgrade kimi-cli` to upgrade.",

    # Info labels
    "info_directory": "Directory",
    "info_session": "Session",
    "info_api_url": "API URL",
    "info_api_key": "API Key",
    "info_model": "Model",
    "info_from_env": "(from {env_var})",
    "info_not_set_login": "not set, send /login to login",
    "info_use_latest_model_tip": "send /login to use our latest kimi-k2.5 model",

    # Status and messages
    "status_update_checking": "checking for updates...",
    "status_update_available": "new version found, run `uv tool upgrade kimi-cli` to upgrade",
    "status_update_auto_updated": "auto updated, restart to use the new version",
    "status_context": "context",

    # Error messages
    "error_llm_not_set": 'LLM not set, send "/login" to login',
    "error_auth_failed": "Authorization failed, please check your login status",
    "error_membership_expired": "Membership expired, please renew your plan",
    "error_quota_exceeded": "Quota exceeded, please upgrade your plan or retry later",
    "error_llm_provider": "LLM provider error: {error}",
    "error_max_steps": "Max number of steps reached: {n_steps}",
    "error_interrupted": "Interrupted by user",
    "error_unknown": "Unknown error: {error}",
    "error_unexpected": "Unexpected error: {error}",

    # Shell mode messages
    "shell_cmd_not_available": '[yellow]"/{cmd}" is not available in shell mode. Press Ctrl-X to switch to agent mode.[/yellow]',
    "shell_cd_warning": "[yellow]Warning: Directory changes are not preserved across command executions.[/yellow]",
    "shell_failed_to_run": "[red]Failed to run shell command: {error}[/red]",
    "shell_unknown_slash_cmd": '[red]Unknown slash command "/{cmd}", type "/" for all available commands[/red]',

    # Exit messages
    "exit_tip": "[grey50]Tip: press Ctrl-D or send 'exit' to quit[/grey50]",
    "exit_bye": "Bye!",

    # Button labels
    "btn_send": "Send",
    "btn_cancel": "Cancel",
    "btn_confirm": "Confirm",
    "btn_yes": "Yes",
    "btn_no": "No",

    # Tool messages
    "tool_executing": "Executing",
    "tool_completed": "Completed",
    "tool_failed": "Failed",
}

# Chinese translations
ZH_TRANSLATIONS: dict[str, str] = {
    # Welcome messages
    "welcome_title": "欢迎使用 Kimi Code CLI！",
    "welcome_help": "发送 /help 获取帮助信息。",
    "welcome_tip": "提示",
    "welcome_webui_tip": "Kimi Code 网页版 GUI 现已提供技术预览。\n     输入 /web 切换，或下次直接运行 `kimi web`。",
    "welcome_new_version": "有新版本可用：{version}。请运行 `uv tool upgrade kimi-cli` 升级。",

    # Info labels
    "info_directory": "工作目录",
    "info_session": "会话",
    "info_api_url": "API 地址",
    "info_api_key": "API 密钥",
    "info_model": "模型",
    "info_from_env": "（来自 {env_var}）",
    "info_not_set_login": "未设置，发送 /login 登录",
    "info_use_latest_model_tip": "发送 /login 使用最新的 kimi-k2.5 模型",

    # Status and messages
    "status_update_checking": "正在检查更新...",
    "status_update_available": "发现新版本，运行 `uv tool upgrade kimi-cli` 升级",
    "status_update_auto_updated": "已自动更新，重启以使用新版本",
    "status_context": "上下文",

    # Error messages
    "error_llm_not_set": 'LLM 未设置，发送 "/login" 登录',
    "error_auth_failed": "授权失败，请检查登录状态",
    "error_membership_expired": "会员已过期，请续订",
    "error_quota_exceeded": "配额已用完，请升级计划或稍后重试",
    "error_llm_provider": "LLM 提供商错误：{error}",
    "error_max_steps": "已达到最大步数：{n_steps}",
    "error_interrupted": "用户中断",
    "error_unknown": "未知错误：{error}",
    "error_unexpected": "意外错误：{error}",

    # Shell mode messages
    "shell_cmd_not_available": '[yellow]"/{cmd}" 在 shell 模式下不可用。按 Ctrl-X 切换到代理模式。[/yellow]',
    "shell_cd_warning": "[yellow]警告：目录更改在命令执行之间不会保留。[/yellow]",
    "shell_failed_to_run": "[red]运行 shell 命令失败：{error}[/red]",
    "shell_unknown_slash_cmd": '[red]未知的斜杠命令 "/{cmd}"，输入 "/" 查看所有可用命令[/red]',

    # Exit messages
    "exit_tip": "[grey50]提示：按 Ctrl-D 或发送 'exit' 退出[/grey50]",
    "exit_bye": "再见！",

    # Button labels
    "btn_send": "发送",
    "btn_cancel": "取消",
    "btn_confirm": "确认",
    "btn_yes": "是",
    "btn_no": "否",

    # Tool messages
    "tool_executing": "正在执行",
    "tool_completed": "已完成",
    "tool_failed": "失败",
}

_TRANSLATIONS: dict[Language, dict[str, str]] = {
    Language.EN: DEFAULT_TRANSLATIONS,
    Language.ZH: ZH_TRANSLATIONS,
}

_current_language: Language = Language.EN


def set_language(lang: Language | str) -> None:
    """Set the current language.

    Args:
        lang: Language code (e.g., 'en', 'zh') or Language enum.
    """
    global _current_language
    if isinstance(lang, str):
        _current_language = Language(lang.lower())
    else:
        _current_language = lang


def get_language() -> Language:
    """Get the current language."""
    return _current_language


def t(key: str, **kwargs: Any) -> str:
    """Translate a key to the current language.

    Args:
        key: The translation key.
        **kwargs: Format arguments for the translation string.

    Returns:
        The translated string, or the key itself if not found.
    """
    translations = _TRANSLATIONS.get(_current_language, DEFAULT_TRANSLATIONS)
    text = translations.get(key, DEFAULT_TRANSLATIONS.get(key, key))
    if kwargs:
        try:
            return text.format(**kwargs)
        except KeyError:
            return text
    return text
