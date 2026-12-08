"""مولّد تلقائياً — مكتبة cc_stats لـ APL.

مكتبة claude_code_stats للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية claude_code_stats، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CC_STATS_FUNCS = {
    "كلاود_كود_إحصاءات_بارسير_بارس_إحصاءات_ذاكرة_مؤقتة": "claude_code_stats.parser.parse_stats_cache",
    "كلاود_كود_إحصاءات_بارسير_بارس_ابي_يرورس_فروم_جسونل": "claude_code_stats.parser.parse_api_errors_from_jsonl",
    "كلاود_كود_إحصاءات_بارسير_بارس_بروجيكت_فولدير_اسم": "claude_code_stats.parser.parse_project_folder_name",
    "كلاود_كود_إحصاءات_بارسير_بارس_بلانس": "claude_code_stats.parser.parse_plans",
    "كلاود_كود_إحصاءات_بارسير_بارس_تودوس": "claude_code_stats.parser.parse_todos",
    "كلاود_كود_إحصاءات_بارسير_بارس_تورن_دوراتيونس_فروم_جسونل": "claude_code_stats.parser.parse_turn_durations_from_jsonl",
    "كلاود_كود_إحصاءات_بارسير_بارس_تول_سوكسيس_راتيس_فروم_جسونل": "claude_code_stats.parser.parse_tool_success_rates_from_jsonl",
    "كلاود_كود_إحصاءات_بارسير_بارس_تول_كالس_فروم_جسونل": "claude_code_stats.parser.parse_tool_calls_from_jsonl",
    "كلاود_كود_إحصاءات_بارسير_بارس_ثينكينج_وساج_فروم_جسونل": "claude_code_stats.parser.parse_thinking_usage_from_jsonl",
    "كلاود_كود_إحصاءات_بارسير_بارس_سيتينجس": "claude_code_stats.parser.parse_settings",
    "كلاود_كود_إحصاءات_بارسير_بارس_سيسيون_ديبث_فروم_جسونل": "claude_code_stats.parser.parse_session_depth_from_jsonl",
    "كلاود_كود_إحصاءات_بارسير_بارس_سيسيونس_فهرس": "claude_code_stats.parser.parse_sessions_index",
    "كلاود_كود_إحصاءات_بارسير_بارس_كلاود_فولدير": "claude_code_stats.parser.parse_claude_folder",
    "كلاود_كود_إحصاءات_بارسير_بارس_كوست_اند_ذاكرة_مؤقتة": "claude_code_stats.parser.parse_cost_and_cache",
    "كلاود_كود_إحصاءات_بارسير_بارس_ملف_هيستوري": "claude_code_stats.parser.parse_file_history",
    "كلاود_كود_إحصاءات_بارسير_بارس_هيستوري_جسونل": "claude_code_stats.parser.parse_history_jsonl",
    "كلاود_كود_إحصاءات_بارسير_بارس_ينستاليد_بلوجينس": "claude_code_stats.parser.parse_installed_plugins",
    "كلاود_كود_إحصاءات_بارسير_جلب_موديل_بريسينج_مفتاح": "claude_code_stats.parser.get_model_pricing_key",
    "كلاود_كود_إحصاءات_بارسير_فاليدات_إحصاءات_ذاكرة_مؤقتة": "claude_code_stats.parser.validate_stats_cache",
    "كلاود_كود_إحصاءات_بارسير_كاتيجوريز_تول": "claude_code_stats.parser.categorize_tool",
    "كلاود_كود_إحصاءات_بارسير_يكستراكت_بروجيكت_اسم": "claude_code_stats.parser.extract_project_name",
    "كلاود_كود_إحصاءات_بارسير_يكستراكت_كود_فروم_جسونل": "claude_code_stats.parser.extract_cwd_from_jsonl",
    "كلاود_كود_إحصاءات_موديلس_ابي_خطأ": "claude_code_stats.models.ApiError",
    "كلاود_كود_إحصاءات_موديلس_الأطول_سيسيون": "claude_code_stats.models.LongestSession",
    "كلاود_كود_إحصاءات_موديلس_بروجيكت_إحصاءات": "claude_code_stats.models.ProjectStats",
    "كلاود_كود_إحصاءات_موديلس_بلان_إحصاءات": "claude_code_stats.models.PlanStats",
    "كلاود_كود_إحصاءات_موديلس_تاسك_إحصاءات": "claude_code_stats.models.TaskStats",
    "كلاود_كود_إحصاءات_موديلس_تورن_دوراتيون": "claude_code_stats.models.TurnDuration",
    "كلاود_كود_إحصاءات_موديلس_تول_سوكسيس_معدل": "claude_code_stats.models.ToolSuccessRate",
    "كلاود_كود_إحصاءات_موديلس_تول_وساج": "claude_code_stats.models.ToolUsage",
    "كلاود_كود_إحصاءات_موديلس_ثينكينج_وساج": "claude_code_stats.models.ThinkingUsage",
    "كلاود_كود_إحصاءات_موديلس_ديلي_اكتيفيتي": "claude_code_stats.models.DailyActivity",
    "كلاود_كود_إحصاءات_موديلس_ديلي_موديل_توكينس": "claude_code_stats.models.DailyModelTokens",
    "كلاود_كود_إحصاءات_موديلس_ذاكرة_مؤقتة_ميتريكس": "claude_code_stats.models.CacheMetrics",
    "كلاود_كود_إحصاءات_موديلس_سلاش_كوماند_وساج": "claude_code_stats.models.SlashCommandUsage",
    "كلاود_كود_إحصاءات_موديلس_سيسيون_ديبث": "claude_code_stats.models.SessionDepth",
    "كلاود_كود_إحصاءات_موديلس_سيسيون_ينتري": "claude_code_stats.models.SessionEntry",
    "كلاود_كود_إحصاءات_موديلس_كلاود_إحصاءات": "claude_code_stats.models.ClaudeStats",
    "كلاود_كود_إحصاءات_موديلس_كلاود_إحصاءات_إلى_قاموس": "claude_code_stats.models.ClaudeStats.to_dict",
    "كلاود_كود_إحصاءات_موديلس_كوست_يستيمات": "claude_code_stats.models.CostEstimate",
    "كلاود_كود_إحصاءات_موديلس_ملف_يديت_إحصاءات": "claude_code_stats.models.FileEditStats",
    "كلاود_كود_إحصاءات_موديلس_موديل_وساج": "claude_code_stats.models.ModelUsage",
    "كلاود_كود_إحصاءات_يكسبورتيرس_يكسبورت_جسون": "claude_code_stats.exporters.export_json",
    "كلاود_كود_إحصاءات_يكسبورتيرس_يكسبورت_هتمل": "claude_code_stats.exporters.export_html",
}

CC_STATS_CONSTS = {
}

IMPORT_MODULES = ['claude_code_stats', 'claude_code_stats.exporters', 'claude_code_stats.models', 'claude_code_stats.parser']
IMPORT_CHECK = r"(?<![\w.])(?:claude_code_stats)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CC_STATS_HELP = [
    "# cc_stats - مكتبة claude_code_stats للغة APL",
]

_CC_STATS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cc_stats_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CC_STATS_CONSTS:
        return CC_STATS_CONSTS[word]
    if word in CC_STATS_FUNCS:
        return CC_STATS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CC_STATS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CC_STATS_TOKEN.sub(_cc_stats_replace, text)
