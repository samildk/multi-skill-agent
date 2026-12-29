from agent.router import build_router_llm, route

PROMPTS = [
    "سلام، خوبی؟",
    "۱۵ درصد از ۲۴۰۰۰۰ چقدر می‌شود؟",
    "این متن را خلاصه و به انگلیسی ترجمه کن: هوش مصنوعی در پزشکی و آموزش کاربرد دارد.",
    "What is 25*17? Also translate 'good morning' to Persian.",
    "Translate to Persian: 'Please summarize the report by Friday.'",
    "What does the word 'summarize' mean?",
    "هوش مصنوعی در حال تغییر دنیاست.",
    "The weather was terrible during our trip last week.",
    "اگر ۳ کیلو سیب ۱۲۰ هزار تومان باشد، ۵ کیلو چقدر می‌شود؟",
    "Can you help me with this?",
]

router_llm = build_router_llm()
for prompt in PROMPTS:
    print(prompt, "\n ->", route(prompt, router_llm).model_dump(mode="json"), "\n")