"""مولّد تلقائياً — مكتبة iclaw لـ APL.

مكتبة inductiveclaw للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية inductiveclaw، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ICLAW_FUNCS = {
    "يندوكتيفيكلاو_إعداد_كلاو_إعداد": "inductiveclaw.config.ClawConfig",
    "يندوكتيفيكلاو_إعداد_وساج_تراكير": "inductiveclaw.config.UsageTracker",
    "يندوكتيفيكلاو_إعداد_يدي_ريكورد": "inductiveclaw.config.IdeaRecord",
    "يندوكتيفيكلاو_اجينت_شغّل": "inductiveclaw.agent.run",
    "يندوكتيفيكلاو_اجينت_يتيراتيون_نتيجة": "inductiveclaw.agent.IterationResult",
    "يندوكتيفيكلاو_باكيندس_أساس_اجينت_تاسك_بروجريس": "inductiveclaw.backends.base.AgentTaskProgress",
    "يندوكتيفيكلاو_باكيندس_أساس_اجينت_تاسك_ستارتيد": "inductiveclaw.backends.base.AgentTaskStarted",
    "يندوكتيفيكلاو_باكيندس_أساس_اجينت_تاسك_نوتيفيكاتيون": "inductiveclaw.backends.base.AgentTaskNotification",
    "يندوكتيفيكلاو_باكيندس_أساس_اجينت_تدفق_يفينت": "inductiveclaw.backends.base.AgentStreamEvent",
    "يندوكتيفيكلاو_باكيندس_أساس_اجينت_تول_نتيجة_بلوك": "inductiveclaw.backends.base.AgentToolResultBlock",
    "يندوكتيفيكلاو_باكيندس_أساس_اجينت_تول_وس_بلوك": "inductiveclaw.backends.base.AgentToolUseBlock",
    "يندوكتيفيكلاو_باكيندس_أساس_اجينت_ثينكينج_بلوك": "inductiveclaw.backends.base.AgentThinkingBlock",
    "يندوكتيفيكلاو_باكيندس_أساس_اجينت_ميساج": "inductiveclaw.backends.base.AgentMessage",
    "يندوكتيفيكلاو_باكيندس_أساس_اجينت_نتيجة": "inductiveclaw.backends.base.AgentResult",
    "يندوكتيفيكلاو_باكيندس_أساس_اجينت_نص_بلوك": "inductiveclaw.backends.base.AgentTextBlock",
    "يندوكتيفيكلاو_باكيندس_أساس_اوتونوماوس_باكيند": "inductiveclaw.backends.base.AutonomousBackend",
    "يندوكتيفيكلاو_باكيندس_أساس_اوتونوماوس_باكيند_شغّل_يتيراتيون": "inductiveclaw.backends.base.AutonomousBackend.run_iteration",
    "يندوكتيفيكلاو_باكيندس_أساس_باكيند_بروسيس_خطأ": "inductiveclaw.backends.base.BackendProcessError",
    "يندوكتيفيكلاو_باكيندس_أساس_باكيند_خطأ": "inductiveclaw.backends.base.BackendError",
    "يندوكتيفيكلاو_باكيندس_أساس_باكيند_كونيكتيون_خطأ": "inductiveclaw.backends.base.BackendConnectionError",
    "يندوكتيفيكلاو_باكيندس_أساس_باكيند_معدل_حد_خطأ": "inductiveclaw.backends.base.BackendRateLimitError",
    "يندوكتيفيكلاو_باكيندس_أساس_باكيند_نوت_فاوند_خطأ": "inductiveclaw.backends.base.BackendNotFoundError",
    "يندوكتيفيكلاو_باكيندس_أساس_ينتيراكتيف_باكيند": "inductiveclaw.backends.base.InteractiveBackend",
    "يندوكتيفيكلاو_باكيندس_أساس_ينتيراكتيف_باكيند_أغلق": "inductiveclaw.backends.base.InteractiveBackend.close",
    "يندوكتيفيكلاو_باكيندس_أساس_ينتيراكتيف_باكيند_بدء": "inductiveclaw.backends.base.InteractiveBackend.start",
    "يندوكتيفيكلاو_باكيندس_أساس_ينتيراكتيف_باكيند_ريسيف": "inductiveclaw.backends.base.InteractiveBackend.receive",
    "يندوكتيفيكلاو_باكيندس_أساس_ينتيراكتيف_باكيند_سيند_ميساج": "inductiveclaw.backends.base.InteractiveBackend.send_message",
    "يندوكتيفيكلاو_باكيندس_إنشاء_اوتونوماوس_باكيند": "inductiveclaw.backends.create_autonomous_backend",
    "يندوكتيفيكلاو_باكيندس_إنشاء_ينتيراكتيف_باكيند": "inductiveclaw.backends.create_interactive_backend",
    "يندوكتيفيكلاو_باكيندس_تول_يكسيكوتور_تول_يكسيكوتور": "inductiveclaw.backends.tool_executor.ToolExecutor",
    "يندوكتيفيكلاو_باكيندس_تول_يكسيكوتور_تول_يكسيكوتور_يكسيكوت": "inductiveclaw.backends.tool_executor.ToolExecutor.execute",
    "يندوكتيفيكلاو_باكيندس_تول_يكسيكوتور_جلب_كل_تول_ستشيماس": "inductiveclaw.backends.tool_executor.get_all_tool_schemas",
    "يندوكتيفيكلاو_باكيندس_جيميني_جيميني_اوتونوماوس_باكيند": "inductiveclaw.backends.gemini.GeminiAutonomousBackend",
    "يندوكتيفيكلاو_باكيندس_جيميني_جيميني_اوتونوماوس_باكيند_شغّل_يتيراتيون": "inductiveclaw.backends.gemini.GeminiAutonomousBackend.run_iteration",
    "يندوكتيفيكلاو_باكيندس_جيميني_جيميني_ينتيراكتيف_باكيند": "inductiveclaw.backends.gemini.GeminiInteractiveBackend",
    "يندوكتيفيكلاو_باكيندس_جيميني_جيميني_ينتيراكتيف_باكيند_أغلق": "inductiveclaw.backends.gemini.GeminiInteractiveBackend.close",
    "يندوكتيفيكلاو_باكيندس_جيميني_جيميني_ينتيراكتيف_باكيند_بدء": "inductiveclaw.backends.gemini.GeminiInteractiveBackend.start",
    "يندوكتيفيكلاو_باكيندس_جيميني_جيميني_ينتيراكتيف_باكيند_ريسيف": "inductiveclaw.backends.gemini.GeminiInteractiveBackend.receive",
    "يندوكتيفيكلاو_باكيندس_جيميني_جيميني_ينتيراكتيف_باكيند_سيند_ميساج": "inductiveclaw.backends.gemini.GeminiInteractiveBackend.send_message",
    "يندوكتيفيكلاو_باكيندس_ساندبوكس_اكتب_ساندبوكس_سيتينجس": "inductiveclaw.backends.sandbox.write_sandbox_settings",
    "يندوكتيفيكلاو_باكيندس_ساندبوكس_تشيك_تول_ساندبوكس": "inductiveclaw.backends.sandbox.check_tool_sandbox",
    "يندوكتيفيكلاو_باكيندس_ساندبوكس_ين_ساندبوكس": "inductiveclaw.backends.sandbox.in_sandbox",
    "يندوكتيفيكلاو_باكيندس_كلاود_كلاود_اوتونوماوس_باكيند": "inductiveclaw.backends.claude.ClaudeAutonomousBackend",
    "يندوكتيفيكلاو_باكيندس_كلاود_كلاود_اوتونوماوس_باكيند_شغّل_يتيراتيون": "inductiveclaw.backends.claude.ClaudeAutonomousBackend.run_iteration",
    "يندوكتيفيكلاو_باكيندس_كلاود_كلاود_ينتيراكتيف_باكيند": "inductiveclaw.backends.claude.ClaudeInteractiveBackend",
    "يندوكتيفيكلاو_باكيندس_كلاود_كلاود_ينتيراكتيف_باكيند_أغلق": "inductiveclaw.backends.claude.ClaudeInteractiveBackend.close",
    "يندوكتيفيكلاو_باكيندس_كلاود_كلاود_ينتيراكتيف_باكيند_بدء": "inductiveclaw.backends.claude.ClaudeInteractiveBackend.start",
    "يندوكتيفيكلاو_باكيندس_كلاود_كلاود_ينتيراكتيف_باكيند_ريسيف": "inductiveclaw.backends.claude.ClaudeInteractiveBackend.receive",
    "يندوكتيفيكلاو_باكيندس_كلاود_كلاود_ينتيراكتيف_باكيند_سيند_ميساج": "inductiveclaw.backends.claude.ClaudeInteractiveBackend.send_message",
    "يندوكتيفيكلاو_باكيندس_كوستس_يستيمات_كوست": "inductiveclaw.backends.costs.estimate_cost",
    "يندوكتيفيكلاو_باكيندس_وبيني_افتح_AI_اوتونوماوس_باكيند": "inductiveclaw.backends.openai.OpenAIAutonomousBackend",
    "يندوكتيفيكلاو_باكيندس_وبيني_افتح_AI_اوتونوماوس_باكيند_شغّل_يتيراتيون": "inductiveclaw.backends.openai.OpenAIAutonomousBackend.run_iteration",
    "يندوكتيفيكلاو_باكيندس_وبيني_افتح_AI_ينتيراكتيف_باكيند": "inductiveclaw.backends.openai.OpenAIInteractiveBackend",
    "يندوكتيفيكلاو_باكيندس_وبيني_افتح_AI_ينتيراكتيف_باكيند_أغلق": "inductiveclaw.backends.openai.OpenAIInteractiveBackend.close",
    "يندوكتيفيكلاو_باكيندس_وبيني_افتح_AI_ينتيراكتيف_باكيند_بدء": "inductiveclaw.backends.openai.OpenAIInteractiveBackend.start",
    "يندوكتيفيكلاو_باكيندس_وبيني_افتح_AI_ينتيراكتيف_باكيند_ريسيف": "inductiveclaw.backends.openai.OpenAIInteractiveBackend.receive",
    "يندوكتيفيكلاو_باكيندس_وبيني_افتح_AI_ينتيراكتيف_باكيند_سيند_ميساج": "inductiveclaw.backends.openai.OpenAIInteractiveBackend.send_message",
    "يندوكتيفيكلاو_بروفيديرس_أساس_أساس_بروفيدير": "inductiveclaw.providers.base.BaseProvider",
    "يندوكتيفيكلاو_بروفيديرس_أساس_أساس_بروفيدير_جلب_باكيند_نوع": "inductiveclaw.providers.base.BaseProvider.get_backend_type",
    "يندوكتيفيكلاو_بروفيديرس_أساس_أساس_بروفيدير_جلب_سدك_ينف": "inductiveclaw.providers.base.BaseProvider.get_sdk_env",
    "يندوكتيفيكلاو_بروفيديرس_أساس_أساس_بروفيدير_جلب_موديل": "inductiveclaw.providers.base.BaseProvider.get_model",
    "يندوكتيفيكلاو_بروفيديرس_أساس_أساس_بروفيدير_ستاتوس_سطر": "inductiveclaw.providers.base.BaseProvider.status_line",
    "يندوكتيفيكلاو_بروفيديرس_أساس_أساس_بروفيدير_كونفيجور": "inductiveclaw.providers.base.BaseProvider.configure",
    "يندوكتيفيكلاو_بروفيديرس_أساس_أساس_بروفيدير_هل_كونفيجوريد": "inductiveclaw.providers.base.BaseProvider.is_configured",
    "يندوكتيفيكلاو_بروفيديرس_أساس_اوث_نمط": "inductiveclaw.providers.base.AuthMode",
    "يندوكتيفيكلاو_بروفيديرس_أساس_بروفيدير_ID": "inductiveclaw.providers.base.ProviderID",
    "يندوكتيفيكلاو_بروفيديرس_أساس_بروفيدير_إعداد": "inductiveclaw.providers.base.ProviderConfig",
    "يندوكتيفيكلاو_بروفيديرس_أساس_بروفيدير_ستاتوس": "inductiveclaw.providers.base.ProviderStatus",
    "يندوكتيفيكلاو_بروفيديرس_أساس_معدل_حد_تراكير": "inductiveclaw.providers.base.RateLimitTracker",
    "يندوكتيفيكلاو_بروفيديرس_أساس_معدل_حد_تراكير_ريسيت": "inductiveclaw.providers.base.RateLimitTracker.reset",
    "يندوكتيفيكلاو_بروفيديرس_أساس_معدل_حد_تراكير_ريكورد_هيت": "inductiveclaw.providers.base.RateLimitTracker.record_hit",
    "يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير": "inductiveclaw.providers.anthropic.AnthropicProvider",
    "يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_اوتو_ديتيكت": "inductiveclaw.providers.anthropic.AnthropicProvider.auto_detect",
    "يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_جلب_باكيند_نوع": "inductiveclaw.providers.anthropic.AnthropicProvider.get_backend_type",
    "يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_جلب_سدك_ينف": "inductiveclaw.providers.anthropic.AnthropicProvider.get_sdk_env",
    "يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_جلب_موديل": "inductiveclaw.providers.anthropic.AnthropicProvider.get_model",
    "يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_ستاتوس_سطر": "inductiveclaw.providers.anthropic.AnthropicProvider.status_line",
    "يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_كونفيجور": "inductiveclaw.providers.anthropic.AnthropicProvider.configure",
    "يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_هل_كونفيجوريد": "inductiveclaw.providers.anthropic.AnthropicProvider.is_configured",
    "يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري": "inductiveclaw.providers.ProviderRegistry",
    "يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري_اوتو_ديتيكت": "inductiveclaw.providers.ProviderRegistry.auto_detect",
    "يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري_حمّل_إعداد": "inductiveclaw.providers.ProviderRegistry.load_config",
    "يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري_ساف_إعداد": "inductiveclaw.providers.ProviderRegistry.save_config",
    "يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري_ضبط_اكتيف": "inductiveclaw.providers.ProviderRegistry.set_active",
    "يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري_كونفيجوريد_بروفيديرس": "inductiveclaw.providers.ProviderRegistry.configured_providers",
    "يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري_هاندل_معدل_حد": "inductiveclaw.providers.ProviderRegistry.handle_rate_limit",
    "يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري_ينابل_سيكلينج": "inductiveclaw.providers.ProviderRegistry.enable_cycling",
    "يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_بروفيدير": "inductiveclaw.providers.gemini.GeminiProvider",
    "يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_بروفيدير_جلب_باكيند_نوع": "inductiveclaw.providers.gemini.GeminiProvider.get_backend_type",
    "يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_بروفيدير_جلب_سدك_ينف": "inductiveclaw.providers.gemini.GeminiProvider.get_sdk_env",
    "يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_بروفيدير_جلب_موديل": "inductiveclaw.providers.gemini.GeminiProvider.get_model",
    "يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_بروفيدير_ستاتوس_سطر": "inductiveclaw.providers.gemini.GeminiProvider.status_line",
    "يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_بروفيدير_كونفيجور": "inductiveclaw.providers.gemini.GeminiProvider.configure",
    "يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_بروفيدير_هل_كونفيجوريد": "inductiveclaw.providers.gemini.GeminiProvider.is_configured",
    "يندوكتيفيكلاو_بروفيديرس_وبيني_افتح_AI_بروفيدير": "inductiveclaw.providers.openai.OpenAIProvider",
    "يندوكتيفيكلاو_بروفيديرس_وبيني_افتح_AI_بروفيدير_جلب_باكيند_نوع": "inductiveclaw.providers.openai.OpenAIProvider.get_backend_type",
    "يندوكتيفيكلاو_بروفيديرس_وبيني_افتح_AI_بروفيدير_جلب_سدك_ينف": "inductiveclaw.providers.openai.OpenAIProvider.get_sdk_env",
    "يندوكتيفيكلاو_بروفيديرس_وبيني_افتح_AI_بروفيدير_جلب_موديل": "inductiveclaw.providers.openai.OpenAIProvider.get_model",
    "يندوكتيفيكلاو_بروفيديرس_وبيني_افتح_AI_بروفيدير_ستاتوس_سطر": "inductiveclaw.providers.openai.OpenAIProvider.status_line",
    "يندوكتيفيكلاو_بروفيديرس_وبيني_افتح_AI_بروفيدير_كونفيجور": "inductiveclaw.providers.openai.OpenAIProvider.configure",
    "يندوكتيفيكلاو_بروفيديرس_وبيني_افتح_AI_بروفيدير_هل_كونفيجوريد": "inductiveclaw.providers.openai.OpenAIProvider.is_configured",
    "يندوكتيفيكلاو_برومبتس_يتيراتيون_بويلد_يتيراتيون_برومبت": "inductiveclaw.prompts.iteration.build_iteration_prompt",
    "يندوكتيفيكلاو_تولس_إنشاء_يكلاو_تولس": "inductiveclaw.tools.create_iclaw_tools",
    "يندوكتيفيكلاو_تولس_كور_تول_اكتب_دوكس": "inductiveclaw.tools_core.tool_write_docs",
    "يندوكتيفيكلاو_تولس_كور_تول_بروبوس_يدي": "inductiveclaw.tools_core.tool_propose_idea",
    "يندوكتيفيكلاو_تولس_كور_تول_حدّث_باكلوج": "inductiveclaw.tools_core.tool_update_backlog",
    "يندوكتيفيكلاو_تولس_كور_تول_خذ_سكرينشوت": "inductiveclaw.tools_core.tool_take_screenshot",
    "يندوكتيفيكلاو_تولس_كور_تول_سموك_تيست": "inductiveclaw.tools_core.tool_smoke_test",
    "يندوكتيفيكلاو_تولس_كور_تول_سيلف_يفالوات": "inductiveclaw.tools_core.tool_self_evaluate",
    "يندوكتيفيكلاو_ديسبلي_شو_اجينت_نص": "inductiveclaw.display.show_agent_text",
    "يندوكتيفيكلاو_ديسبلي_شو_بانير": "inductiveclaw.display.show_banner",
    "يندوكتيفيكلاو_ديسبلي_شو_بانير_ينتيراكتيف": "inductiveclaw.display.show_banner_interactive",
    "يندوكتيفيكلاو_ديسبلي_شو_تول_استدعاء": "inductiveclaw.display.show_tool_call",
    "يندوكتيفيكلاو_ديسبلي_شو_خطأ": "inductiveclaw.display.show_error",
    "يندوكتيفيكلاو_ديسبلي_شو_سوماري": "inductiveclaw.display.show_summary",
    "يندوكتيفيكلاو_ديسبلي_شو_فيتور_كومبليتيد": "inductiveclaw.display.show_feature_completed",
    "يندوكتيفيكلاو_ديسبلي_شو_كواليتي_ريتشيد": "inductiveclaw.display.show_quality_reached",
    "يندوكتيفيكلاو_ديسبلي_شو_نتيجة": "inductiveclaw.display.show_result",
    "يندوكتيفيكلاو_ديسبلي_شو_يتيراتيون_هيدير": "inductiveclaw.display.show_iteration_header",
    "يندوكتيفيكلاو_ديسبلي_شو_يدي_ترانسيتيون": "inductiveclaw.display.show_idea_transition",
    "يندوكتيفيكلاو_ديسبلي_شو_ينتيراكتيف_ريسبونس": "inductiveclaw.display.show_interactive_response",
    "يندوكتيفيكلاو_ديسبلي_شو_ينتيراكتيف_سوماري": "inductiveclaw.display.show_interactive_summary",
    "يندوكتيفيكلاو_ديسبلي_شو_ينتيروبتيد": "inductiveclaw.display.show_interrupted",
    "يندوكتيفيكلاو_سموك_ساف_سموك_ريبورت": "inductiveclaw.smoke.save_smoke_report",
    "يندوكتيفيكلاو_سموك_شغّل_سموك_تيست": "inductiveclaw.smoke.run_smoke_test",
    "يندوكتيفيكلاو_سموك_فورمات_سموك_ريبورت": "inductiveclaw.smoke.format_smoke_report",
    "يندوكتيفيكلاو_ينتيراكتيف_شغّل_ينتيراكتيف": "inductiveclaw.interactive.run_interactive",
}

ICLAW_CONSTS = {
    "يندوكتيفيكلاو_اجينت_MAX_كونسيكوتيف_يرورس": "inductiveclaw.agent.MAX_CONSECUTIVE_ERRORS",
    "يندوكتيفيكلاو_اجينت_سيستيم_برومبت": "inductiveclaw.agent.SYSTEM_PROMPT",
    "يندوكتيفيكلاو_باكيندس_TYPE_تشيكينج": "inductiveclaw.backends.TYPE_CHECKING",
    "يندوكتيفيكلاو_بروفيديرس_TYPE_تشيكينج": "inductiveclaw.providers.TYPE_CHECKING",
    "يندوكتيفيكلاو_بروفيديرس_جيميني_جوجل_OAUTH_INFO": "inductiveclaw.providers.gemini.GOOGLE_OAUTH_INFO",
    "يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_API_KEY_INFO": "inductiveclaw.providers.gemini.GEMINI_API_KEY_INFO",
    "يندوكتيفيكلاو_بروفيديرس_وبيني_CODEX_APP_سيرفير_INFO": "inductiveclaw.providers.openai.CODEX_APP_SERVER_INFO",
    "يندوكتيفيكلاو_بروفيديرس_وبيني_وبيني_API_KEY_INFO": "inductiveclaw.providers.openai.OPENAI_API_KEY_INFO",
    "يندوكتيفيكلاو_برومبتس_سيستيم_برومبت": "inductiveclaw.prompts.SYSTEM_PROMPT",
    "يندوكتيفيكلاو_برومبتس_سيستيم_سيستيم_برومبت": "inductiveclaw.prompts.system.SYSTEM_PROMPT",
    "يندوكتيفيكلاو_برومبتس_يتيراتيون_TYPE_تشيكينج": "inductiveclaw.prompts.iteration.TYPE_CHECKING",
    "يندوكتيفيكلاو_تولس_TYPE_تشيكينج": "inductiveclaw.tools.TYPE_CHECKING",
    "يندوكتيفيكلاو_ديسبلي_TYPE_تشيكينج": "inductiveclaw.display.TYPE_CHECKING",
    "يندوكتيفيكلاو_ديسبلي_بانير": "inductiveclaw.display.BANNER",
}

IMPORT_MODULES = ['inductiveclaw', 'inductiveclaw.agent', 'inductiveclaw.backends', 'inductiveclaw.backends.base', 'inductiveclaw.backends.claude', 'inductiveclaw.backends.costs', 'inductiveclaw.backends.gemini', 'inductiveclaw.backends.openai', 'inductiveclaw.backends.sandbox', 'inductiveclaw.backends.tool_executor', 'inductiveclaw.config', 'inductiveclaw.display', 'inductiveclaw.interactive', 'inductiveclaw.prompts', 'inductiveclaw.prompts.iteration', 'inductiveclaw.prompts.system', 'inductiveclaw.providers', 'inductiveclaw.providers.anthropic', 'inductiveclaw.providers.base', 'inductiveclaw.providers.gemini', 'inductiveclaw.providers.openai', 'inductiveclaw.smoke', 'inductiveclaw.tools', 'inductiveclaw.tools_core']
IMPORT_CHECK = r"(?<![\w.])(?:inductiveclaw)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ICLAW_HELP = [
    "# iclaw - مكتبة inductiveclaw للغة APL",
]

_ICLAW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iclaw_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ICLAW_CONSTS:
        return ICLAW_CONSTS[word]
    if word in ICLAW_FUNCS:
        return ICLAW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ICLAW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ICLAW_TOKEN.sub(_iclaw_replace, text)
