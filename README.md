# مكتبة cc_stats للغة APL

مكتبة claude_code_stats للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `claude_code_stats`.

## التثبيت

```
عمار مكتبة تحميل cc_stats
```

أو من داخل مشروعك:

```apl
استورد claude_code_stats
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `claude_code_stats`، فلازم تكون متسطبة:

```
pip install cc-stats
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 44، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كلاود_كود_إحصاءات_بارسير_بارس_إحصاءات_ذاكرة_مؤقتة` | `claude_code_stats.parser.parse_stats_cache` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_ابي_يرورس_فروم_جسونل` | `claude_code_stats.parser.parse_api_errors_from_jsonl` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_بروجيكت_فولدير_اسم` | `claude_code_stats.parser.parse_project_folder_name` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_بلانس` | `claude_code_stats.parser.parse_plans` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_تودوس` | `claude_code_stats.parser.parse_todos` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_تورن_دوراتيونس_فروم_جسونل` | `claude_code_stats.parser.parse_turn_durations_from_jsonl` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_تول_سوكسيس_راتيس_فروم_جسونل` | `claude_code_stats.parser.parse_tool_success_rates_from_jsonl` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_تول_كالس_فروم_جسونل` | `claude_code_stats.parser.parse_tool_calls_from_jsonl` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_ثينكينج_وساج_فروم_جسونل` | `claude_code_stats.parser.parse_thinking_usage_from_jsonl` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_سيتينجس` | `claude_code_stats.parser.parse_settings` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_سيسيون_ديبث_فروم_جسونل` | `claude_code_stats.parser.parse_session_depth_from_jsonl` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_سيسيونس_فهرس` | `claude_code_stats.parser.parse_sessions_index` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_كلاود_فولدير` | `claude_code_stats.parser.parse_claude_folder` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_كوست_اند_ذاكرة_مؤقتة` | `claude_code_stats.parser.parse_cost_and_cache` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_ملف_هيستوري` | `claude_code_stats.parser.parse_file_history` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_هيستوري_جسونل` | `claude_code_stats.parser.parse_history_jsonl` | دالة |
| `كلاود_كود_إحصاءات_بارسير_بارس_ينستاليد_بلوجينس` | `claude_code_stats.parser.parse_installed_plugins` | دالة |
| `كلاود_كود_إحصاءات_بارسير_جلب_موديل_بريسينج_مفتاح` | `claude_code_stats.parser.get_model_pricing_key` | دالة |
| `كلاود_كود_إحصاءات_بارسير_فاليدات_إحصاءات_ذاكرة_مؤقتة` | `claude_code_stats.parser.validate_stats_cache` | دالة |
| `كلاود_كود_إحصاءات_بارسير_كاتيجوريز_تول` | `claude_code_stats.parser.categorize_tool` | دالة |
| `كلاود_كود_إحصاءات_بارسير_يكستراكت_بروجيكت_اسم` | `claude_code_stats.parser.extract_project_name` | دالة |
| `كلاود_كود_إحصاءات_بارسير_يكستراكت_كود_فروم_جسونل` | `claude_code_stats.parser.extract_cwd_from_jsonl` | دالة |
| `كلاود_كود_إحصاءات_موديلس_ابي_خطأ` | `claude_code_stats.models.ApiError` | دالة |
| `كلاود_كود_إحصاءات_موديلس_الأطول_سيسيون` | `claude_code_stats.models.LongestSession` | دالة |
| `كلاود_كود_إحصاءات_موديلس_بروجيكت_إحصاءات` | `claude_code_stats.models.ProjectStats` | دالة |
| `كلاود_كود_إحصاءات_موديلس_بلان_إحصاءات` | `claude_code_stats.models.PlanStats` | دالة |
| `كلاود_كود_إحصاءات_موديلس_تاسك_إحصاءات` | `claude_code_stats.models.TaskStats` | دالة |
| `كلاود_كود_إحصاءات_موديلس_تورن_دوراتيون` | `claude_code_stats.models.TurnDuration` | دالة |
| `كلاود_كود_إحصاءات_موديلس_تول_سوكسيس_معدل` | `claude_code_stats.models.ToolSuccessRate` | دالة |
| `كلاود_كود_إحصاءات_موديلس_تول_وساج` | `claude_code_stats.models.ToolUsage` | دالة |
| `كلاود_كود_إحصاءات_موديلس_ثينكينج_وساج` | `claude_code_stats.models.ThinkingUsage` | دالة |
| `كلاود_كود_إحصاءات_موديلس_ديلي_اكتيفيتي` | `claude_code_stats.models.DailyActivity` | دالة |
| `كلاود_كود_إحصاءات_موديلس_ديلي_موديل_توكينس` | `claude_code_stats.models.DailyModelTokens` | دالة |
| `كلاود_كود_إحصاءات_موديلس_ذاكرة_مؤقتة_ميتريكس` | `claude_code_stats.models.CacheMetrics` | دالة |
| `كلاود_كود_إحصاءات_موديلس_سلاش_كوماند_وساج` | `claude_code_stats.models.SlashCommandUsage` | دالة |
| `كلاود_كود_إحصاءات_موديلس_سيسيون_ديبث` | `claude_code_stats.models.SessionDepth` | دالة |
| `كلاود_كود_إحصاءات_موديلس_سيسيون_ينتري` | `claude_code_stats.models.SessionEntry` | دالة |
| `كلاود_كود_إحصاءات_موديلس_كلاود_إحصاءات` | `claude_code_stats.models.ClaudeStats` | دالة |
| `كلاود_كود_إحصاءات_موديلس_كلاود_إحصاءات_إلى_قاموس` | `claude_code_stats.models.ClaudeStats.to_dict` | دالة |
| `كلاود_كود_إحصاءات_موديلس_كوست_يستيمات` | `claude_code_stats.models.CostEstimate` | دالة |
| `كلاود_كود_إحصاءات_موديلس_ملف_يديت_إحصاءات` | `claude_code_stats.models.FileEditStats` | دالة |
| `كلاود_كود_إحصاءات_موديلس_موديل_وساج` | `claude_code_stats.models.ModelUsage` | دالة |
| `كلاود_كود_إحصاءات_يكسبورتيرس_يكسبورت_جسون` | `claude_code_stats.exporters.export_json` | دالة |
| `كلاود_كود_إحصاءات_يكسبورتيرس_يكسبورت_هتمل` | `claude_code_stats.exporters.export_html` | دالة |
