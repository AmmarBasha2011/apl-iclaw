# مكتبة iclaw للغة APL

مكتبة inductiveclaw للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `inductiveclaw`.

## التثبيت

```
عمار مكتبة تحميل iclaw
```

أو من داخل مشروعك:

```apl
استورد inductiveclaw
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `inductiveclaw`، فلازم تكون متسطبة:

```
pip install iclaw
```

## الكلمات اللي بتضيفها

**141 عنصراً عربياً** (الدوال: 127، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يندوكتيفيكلاو_إعداد_كلاو_إعداد` | `inductiveclaw.config.ClawConfig` | دالة |
| `يندوكتيفيكلاو_إعداد_وساج_تراكير` | `inductiveclaw.config.UsageTracker` | دالة |
| `يندوكتيفيكلاو_إعداد_يدي_ريكورد` | `inductiveclaw.config.IdeaRecord` | دالة |
| `يندوكتيفيكلاو_اجينت_شغّل` | `inductiveclaw.agent.run` | دالة |
| `يندوكتيفيكلاو_اجينت_يتيراتيون_نتيجة` | `inductiveclaw.agent.IterationResult` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_اجينت_تاسك_بروجريس` | `inductiveclaw.backends.base.AgentTaskProgress` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_اجينت_تاسك_ستارتيد` | `inductiveclaw.backends.base.AgentTaskStarted` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_اجينت_تاسك_نوتيفيكاتيون` | `inductiveclaw.backends.base.AgentTaskNotification` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_اجينت_تدفق_يفينت` | `inductiveclaw.backends.base.AgentStreamEvent` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_اجينت_تول_نتيجة_بلوك` | `inductiveclaw.backends.base.AgentToolResultBlock` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_اجينت_تول_وس_بلوك` | `inductiveclaw.backends.base.AgentToolUseBlock` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_اجينت_ثينكينج_بلوك` | `inductiveclaw.backends.base.AgentThinkingBlock` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_اجينت_ميساج` | `inductiveclaw.backends.base.AgentMessage` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_اجينت_نتيجة` | `inductiveclaw.backends.base.AgentResult` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_اجينت_نص_بلوك` | `inductiveclaw.backends.base.AgentTextBlock` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_اوتونوماوس_باكيند` | `inductiveclaw.backends.base.AutonomousBackend` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_اوتونوماوس_باكيند_شغّل_يتيراتيون` | `inductiveclaw.backends.base.AutonomousBackend.run_iteration` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_باكيند_بروسيس_خطأ` | `inductiveclaw.backends.base.BackendProcessError` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_باكيند_خطأ` | `inductiveclaw.backends.base.BackendError` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_باكيند_كونيكتيون_خطأ` | `inductiveclaw.backends.base.BackendConnectionError` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_باكيند_معدل_حد_خطأ` | `inductiveclaw.backends.base.BackendRateLimitError` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_باكيند_نوت_فاوند_خطأ` | `inductiveclaw.backends.base.BackendNotFoundError` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_ينتيراكتيف_باكيند` | `inductiveclaw.backends.base.InteractiveBackend` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_ينتيراكتيف_باكيند_أغلق` | `inductiveclaw.backends.base.InteractiveBackend.close` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_ينتيراكتيف_باكيند_بدء` | `inductiveclaw.backends.base.InteractiveBackend.start` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_ينتيراكتيف_باكيند_ريسيف` | `inductiveclaw.backends.base.InteractiveBackend.receive` | دالة |
| `يندوكتيفيكلاو_باكيندس_أساس_ينتيراكتيف_باكيند_سيند_ميساج` | `inductiveclaw.backends.base.InteractiveBackend.send_message` | دالة |
| `يندوكتيفيكلاو_باكيندس_إنشاء_اوتونوماوس_باكيند` | `inductiveclaw.backends.create_autonomous_backend` | دالة |
| `يندوكتيفيكلاو_باكيندس_إنشاء_ينتيراكتيف_باكيند` | `inductiveclaw.backends.create_interactive_backend` | دالة |
| `يندوكتيفيكلاو_باكيندس_تول_يكسيكوتور_تول_يكسيكوتور` | `inductiveclaw.backends.tool_executor.ToolExecutor` | دالة |
| `يندوكتيفيكلاو_باكيندس_تول_يكسيكوتور_تول_يكسيكوتور_يكسيكوت` | `inductiveclaw.backends.tool_executor.ToolExecutor.execute` | دالة |
| `يندوكتيفيكلاو_باكيندس_تول_يكسيكوتور_جلب_كل_تول_ستشيماس` | `inductiveclaw.backends.tool_executor.get_all_tool_schemas` | دالة |
| `يندوكتيفيكلاو_باكيندس_جيميني_جيميني_اوتونوماوس_باكيند` | `inductiveclaw.backends.gemini.GeminiAutonomousBackend` | دالة |
| `يندوكتيفيكلاو_باكيندس_جيميني_جيميني_اوتونوماوس_باكيند_شغّل_يتيراتيون` | `inductiveclaw.backends.gemini.GeminiAutonomousBackend.run_iteration` | دالة |
| `يندوكتيفيكلاو_باكيندس_جيميني_جيميني_ينتيراكتيف_باكيند` | `inductiveclaw.backends.gemini.GeminiInteractiveBackend` | دالة |
| `يندوكتيفيكلاو_باكيندس_جيميني_جيميني_ينتيراكتيف_باكيند_أغلق` | `inductiveclaw.backends.gemini.GeminiInteractiveBackend.close` | دالة |
| `يندوكتيفيكلاو_باكيندس_جيميني_جيميني_ينتيراكتيف_باكيند_بدء` | `inductiveclaw.backends.gemini.GeminiInteractiveBackend.start` | دالة |
| `يندوكتيفيكلاو_باكيندس_جيميني_جيميني_ينتيراكتيف_باكيند_ريسيف` | `inductiveclaw.backends.gemini.GeminiInteractiveBackend.receive` | دالة |
| `يندوكتيفيكلاو_باكيندس_جيميني_جيميني_ينتيراكتيف_باكيند_سيند_ميساج` | `inductiveclaw.backends.gemini.GeminiInteractiveBackend.send_message` | دالة |
| `يندوكتيفيكلاو_باكيندس_ساندبوكس_اكتب_ساندبوكس_سيتينجس` | `inductiveclaw.backends.sandbox.write_sandbox_settings` | دالة |
| `يندوكتيفيكلاو_باكيندس_ساندبوكس_تشيك_تول_ساندبوكس` | `inductiveclaw.backends.sandbox.check_tool_sandbox` | دالة |
| `يندوكتيفيكلاو_باكيندس_ساندبوكس_ين_ساندبوكس` | `inductiveclaw.backends.sandbox.in_sandbox` | دالة |
| `يندوكتيفيكلاو_باكيندس_كلاود_كلاود_اوتونوماوس_باكيند` | `inductiveclaw.backends.claude.ClaudeAutonomousBackend` | دالة |
| `يندوكتيفيكلاو_باكيندس_كلاود_كلاود_اوتونوماوس_باكيند_شغّل_يتيراتيون` | `inductiveclaw.backends.claude.ClaudeAutonomousBackend.run_iteration` | دالة |
| `يندوكتيفيكلاو_باكيندس_كلاود_كلاود_ينتيراكتيف_باكيند` | `inductiveclaw.backends.claude.ClaudeInteractiveBackend` | دالة |
| `يندوكتيفيكلاو_باكيندس_كلاود_كلاود_ينتيراكتيف_باكيند_أغلق` | `inductiveclaw.backends.claude.ClaudeInteractiveBackend.close` | دالة |
| `يندوكتيفيكلاو_باكيندس_كلاود_كلاود_ينتيراكتيف_باكيند_بدء` | `inductiveclaw.backends.claude.ClaudeInteractiveBackend.start` | دالة |
| `يندوكتيفيكلاو_باكيندس_كلاود_كلاود_ينتيراكتيف_باكيند_ريسيف` | `inductiveclaw.backends.claude.ClaudeInteractiveBackend.receive` | دالة |
| `يندوكتيفيكلاو_باكيندس_كلاود_كلاود_ينتيراكتيف_باكيند_سيند_ميساج` | `inductiveclaw.backends.claude.ClaudeInteractiveBackend.send_message` | دالة |
| `يندوكتيفيكلاو_باكيندس_كوستس_يستيمات_كوست` | `inductiveclaw.backends.costs.estimate_cost` | دالة |
| `يندوكتيفيكلاو_باكيندس_وبيني_افتح_AI_اوتونوماوس_باكيند` | `inductiveclaw.backends.openai.OpenAIAutonomousBackend` | دالة |
| `يندوكتيفيكلاو_باكيندس_وبيني_افتح_AI_اوتونوماوس_باكيند_شغّل_يتيراتيون` | `inductiveclaw.backends.openai.OpenAIAutonomousBackend.run_iteration` | دالة |
| `يندوكتيفيكلاو_باكيندس_وبيني_افتح_AI_ينتيراكتيف_باكيند` | `inductiveclaw.backends.openai.OpenAIInteractiveBackend` | دالة |
| `يندوكتيفيكلاو_باكيندس_وبيني_افتح_AI_ينتيراكتيف_باكيند_أغلق` | `inductiveclaw.backends.openai.OpenAIInteractiveBackend.close` | دالة |
| `يندوكتيفيكلاو_باكيندس_وبيني_افتح_AI_ينتيراكتيف_باكيند_بدء` | `inductiveclaw.backends.openai.OpenAIInteractiveBackend.start` | دالة |
| `يندوكتيفيكلاو_باكيندس_وبيني_افتح_AI_ينتيراكتيف_باكيند_ريسيف` | `inductiveclaw.backends.openai.OpenAIInteractiveBackend.receive` | دالة |
| `يندوكتيفيكلاو_باكيندس_وبيني_افتح_AI_ينتيراكتيف_باكيند_سيند_ميساج` | `inductiveclaw.backends.openai.OpenAIInteractiveBackend.send_message` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_أساس_أساس_بروفيدير` | `inductiveclaw.providers.base.BaseProvider` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_أساس_أساس_بروفيدير_جلب_باكيند_نوع` | `inductiveclaw.providers.base.BaseProvider.get_backend_type` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_أساس_أساس_بروفيدير_جلب_سدك_ينف` | `inductiveclaw.providers.base.BaseProvider.get_sdk_env` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_أساس_أساس_بروفيدير_جلب_موديل` | `inductiveclaw.providers.base.BaseProvider.get_model` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_أساس_أساس_بروفيدير_ستاتوس_سطر` | `inductiveclaw.providers.base.BaseProvider.status_line` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_أساس_أساس_بروفيدير_كونفيجور` | `inductiveclaw.providers.base.BaseProvider.configure` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_أساس_أساس_بروفيدير_هل_كونفيجوريد` | `inductiveclaw.providers.base.BaseProvider.is_configured` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_أساس_اوث_نمط` | `inductiveclaw.providers.base.AuthMode` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_أساس_بروفيدير_ID` | `inductiveclaw.providers.base.ProviderID` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_أساس_بروفيدير_إعداد` | `inductiveclaw.providers.base.ProviderConfig` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_أساس_بروفيدير_ستاتوس` | `inductiveclaw.providers.base.ProviderStatus` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_أساس_معدل_حد_تراكير` | `inductiveclaw.providers.base.RateLimitTracker` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_أساس_معدل_حد_تراكير_ريسيت` | `inductiveclaw.providers.base.RateLimitTracker.reset` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_أساس_معدل_حد_تراكير_ريكورد_هيت` | `inductiveclaw.providers.base.RateLimitTracker.record_hit` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير` | `inductiveclaw.providers.anthropic.AnthropicProvider` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_اوتو_ديتيكت` | `inductiveclaw.providers.anthropic.AnthropicProvider.auto_detect` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_جلب_باكيند_نوع` | `inductiveclaw.providers.anthropic.AnthropicProvider.get_backend_type` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_جلب_سدك_ينف` | `inductiveclaw.providers.anthropic.AnthropicProvider.get_sdk_env` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_جلب_موديل` | `inductiveclaw.providers.anthropic.AnthropicProvider.get_model` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_ستاتوس_سطر` | `inductiveclaw.providers.anthropic.AnthropicProvider.status_line` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_كونفيجور` | `inductiveclaw.providers.anthropic.AnthropicProvider.configure` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_هل_كونفيجوريد` | `inductiveclaw.providers.anthropic.AnthropicProvider.is_configured` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري` | `inductiveclaw.providers.ProviderRegistry` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري_اوتو_ديتيكت` | `inductiveclaw.providers.ProviderRegistry.auto_detect` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري_حمّل_إعداد` | `inductiveclaw.providers.ProviderRegistry.load_config` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري_ساف_إعداد` | `inductiveclaw.providers.ProviderRegistry.save_config` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري_ضبط_اكتيف` | `inductiveclaw.providers.ProviderRegistry.set_active` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري_كونفيجوريد_بروفيديرس` | `inductiveclaw.providers.ProviderRegistry.configured_providers` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري_هاندل_معدل_حد` | `inductiveclaw.providers.ProviderRegistry.handle_rate_limit` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_بروفيدير_ريجيستري_ينابل_سيكلينج` | `inductiveclaw.providers.ProviderRegistry.enable_cycling` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_بروفيدير` | `inductiveclaw.providers.gemini.GeminiProvider` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_بروفيدير_جلب_باكيند_نوع` | `inductiveclaw.providers.gemini.GeminiProvider.get_backend_type` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_بروفيدير_جلب_سدك_ينف` | `inductiveclaw.providers.gemini.GeminiProvider.get_sdk_env` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_بروفيدير_جلب_موديل` | `inductiveclaw.providers.gemini.GeminiProvider.get_model` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_بروفيدير_ستاتوس_سطر` | `inductiveclaw.providers.gemini.GeminiProvider.status_line` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_بروفيدير_كونفيجور` | `inductiveclaw.providers.gemini.GeminiProvider.configure` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_بروفيدير_هل_كونفيجوريد` | `inductiveclaw.providers.gemini.GeminiProvider.is_configured` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_وبيني_افتح_AI_بروفيدير` | `inductiveclaw.providers.openai.OpenAIProvider` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_وبيني_افتح_AI_بروفيدير_جلب_باكيند_نوع` | `inductiveclaw.providers.openai.OpenAIProvider.get_backend_type` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_وبيني_افتح_AI_بروفيدير_جلب_سدك_ينف` | `inductiveclaw.providers.openai.OpenAIProvider.get_sdk_env` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_وبيني_افتح_AI_بروفيدير_جلب_موديل` | `inductiveclaw.providers.openai.OpenAIProvider.get_model` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_وبيني_افتح_AI_بروفيدير_ستاتوس_سطر` | `inductiveclaw.providers.openai.OpenAIProvider.status_line` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_وبيني_افتح_AI_بروفيدير_كونفيجور` | `inductiveclaw.providers.openai.OpenAIProvider.configure` | دالة |
| `يندوكتيفيكلاو_بروفيديرس_وبيني_افتح_AI_بروفيدير_هل_كونفيجوريد` | `inductiveclaw.providers.openai.OpenAIProvider.is_configured` | دالة |
| `يندوكتيفيكلاو_برومبتس_يتيراتيون_بويلد_يتيراتيون_برومبت` | `inductiveclaw.prompts.iteration.build_iteration_prompt` | دالة |
| `يندوكتيفيكلاو_تولس_إنشاء_يكلاو_تولس` | `inductiveclaw.tools.create_iclaw_tools` | دالة |
| `يندوكتيفيكلاو_تولس_كور_تول_اكتب_دوكس` | `inductiveclaw.tools_core.tool_write_docs` | دالة |
| `يندوكتيفيكلاو_تولس_كور_تول_بروبوس_يدي` | `inductiveclaw.tools_core.tool_propose_idea` | دالة |
| `يندوكتيفيكلاو_تولس_كور_تول_حدّث_باكلوج` | `inductiveclaw.tools_core.tool_update_backlog` | دالة |
| `يندوكتيفيكلاو_تولس_كور_تول_خذ_سكرينشوت` | `inductiveclaw.tools_core.tool_take_screenshot` | دالة |
| `يندوكتيفيكلاو_تولس_كور_تول_سموك_تيست` | `inductiveclaw.tools_core.tool_smoke_test` | دالة |
| `يندوكتيفيكلاو_تولس_كور_تول_سيلف_يفالوات` | `inductiveclaw.tools_core.tool_self_evaluate` | دالة |
| `يندوكتيفيكلاو_ديسبلي_شو_اجينت_نص` | `inductiveclaw.display.show_agent_text` | دالة |
| `يندوكتيفيكلاو_ديسبلي_شو_بانير` | `inductiveclaw.display.show_banner` | دالة |
| `يندوكتيفيكلاو_ديسبلي_شو_بانير_ينتيراكتيف` | `inductiveclaw.display.show_banner_interactive` | دالة |
| `يندوكتيفيكلاو_ديسبلي_شو_تول_استدعاء` | `inductiveclaw.display.show_tool_call` | دالة |
| `يندوكتيفيكلاو_ديسبلي_شو_خطأ` | `inductiveclaw.display.show_error` | دالة |
| `يندوكتيفيكلاو_ديسبلي_شو_سوماري` | `inductiveclaw.display.show_summary` | دالة |
| `يندوكتيفيكلاو_ديسبلي_شو_فيتور_كومبليتيد` | `inductiveclaw.display.show_feature_completed` | دالة |
| `يندوكتيفيكلاو_ديسبلي_شو_كواليتي_ريتشيد` | `inductiveclaw.display.show_quality_reached` | دالة |
| `يندوكتيفيكلاو_ديسبلي_شو_نتيجة` | `inductiveclaw.display.show_result` | دالة |
| `يندوكتيفيكلاو_ديسبلي_شو_يتيراتيون_هيدير` | `inductiveclaw.display.show_iteration_header` | دالة |
| `يندوكتيفيكلاو_ديسبلي_شو_يدي_ترانسيتيون` | `inductiveclaw.display.show_idea_transition` | دالة |
| `يندوكتيفيكلاو_ديسبلي_شو_ينتيراكتيف_ريسبونس` | `inductiveclaw.display.show_interactive_response` | دالة |
| `يندوكتيفيكلاو_ديسبلي_شو_ينتيراكتيف_سوماري` | `inductiveclaw.display.show_interactive_summary` | دالة |
| `يندوكتيفيكلاو_ديسبلي_شو_ينتيروبتيد` | `inductiveclaw.display.show_interrupted` | دالة |
| `يندوكتيفيكلاو_سموك_ساف_سموك_ريبورت` | `inductiveclaw.smoke.save_smoke_report` | دالة |
| `يندوكتيفيكلاو_سموك_شغّل_سموك_تيست` | `inductiveclaw.smoke.run_smoke_test` | دالة |
| `يندوكتيفيكلاو_سموك_فورمات_سموك_ريبورت` | `inductiveclaw.smoke.format_smoke_report` | دالة |
| `يندوكتيفيكلاو_ينتيراكتيف_شغّل_ينتيراكتيف` | `inductiveclaw.interactive.run_interactive` | دالة |
| `يندوكتيفيكلاو_اجينت_MAX_كونسيكوتيف_يرورس` | `inductiveclaw.agent.MAX_CONSECUTIVE_ERRORS` | ثابت |
| `يندوكتيفيكلاو_اجينت_سيستيم_برومبت` | `inductiveclaw.agent.SYSTEM_PROMPT` | ثابت |
| `يندوكتيفيكلاو_باكيندس_TYPE_تشيكينج` | `inductiveclaw.backends.TYPE_CHECKING` | ثابت |
| `يندوكتيفيكلاو_بروفيديرس_TYPE_تشيكينج` | `inductiveclaw.providers.TYPE_CHECKING` | ثابت |
| `يندوكتيفيكلاو_بروفيديرس_جيميني_جوجل_OAUTH_INFO` | `inductiveclaw.providers.gemini.GOOGLE_OAUTH_INFO` | ثابت |
| `يندوكتيفيكلاو_بروفيديرس_جيميني_جيميني_API_KEY_INFO` | `inductiveclaw.providers.gemini.GEMINI_API_KEY_INFO` | ثابت |
| `يندوكتيفيكلاو_بروفيديرس_وبيني_CODEX_APP_سيرفير_INFO` | `inductiveclaw.providers.openai.CODEX_APP_SERVER_INFO` | ثابت |
| `يندوكتيفيكلاو_بروفيديرس_وبيني_وبيني_API_KEY_INFO` | `inductiveclaw.providers.openai.OPENAI_API_KEY_INFO` | ثابت |
| `يندوكتيفيكلاو_برومبتس_سيستيم_برومبت` | `inductiveclaw.prompts.SYSTEM_PROMPT` | ثابت |
| `يندوكتيفيكلاو_برومبتس_سيستيم_سيستيم_برومبت` | `inductiveclaw.prompts.system.SYSTEM_PROMPT` | ثابت |
| `يندوكتيفيكلاو_برومبتس_يتيراتيون_TYPE_تشيكينج` | `inductiveclaw.prompts.iteration.TYPE_CHECKING` | ثابت |
| `يندوكتيفيكلاو_تولس_TYPE_تشيكينج` | `inductiveclaw.tools.TYPE_CHECKING` | ثابت |
| `يندوكتيفيكلاو_ديسبلي_TYPE_تشيكينج` | `inductiveclaw.display.TYPE_CHECKING` | ثابت |
| `يندوكتيفيكلاو_ديسبلي_بانير` | `inductiveclaw.display.BANNER` | ثابت |
