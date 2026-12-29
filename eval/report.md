# Routing evaluation

Model: `google/gemma-4-26b-a4b-it:free python scripts/smoke_test.py`

- Skill detection: 15/15
- Detection with correct order and chaining: 15/15

| # | Prompt | Expected | Got | Result |
|---|---|---|---|---|
| 1 | صبح بخیر! امروز حالت چطور است؟ | general_chat | general_chat | pass |
| 2 | Can you recommend a good book for a long flight? | general_chat | general_chat | pass |
| 3 | Summarize this paragraph: Our team met on Monday to review the budget. Spending was higher than planned, mainly because of travel, so we agreed to cut trips next quarter. | summarizer | summarizer | pass |
| 4 | این متن را خلاصه کن: شرکت ما امسال دو محصول جدید عرضه کرد و فروش بیست درصد بیشتر از سال گذشته بود، اما هزینه‌های تبلیغات هم افزایش یافت. | summarizer | summarizer | pass |
| 5 | «I will call you tomorrow» را به فارسی ترجمه کن | translator | translator | pass |
| 6 | How do you say «خسته نباشید» in English? | translator | translator | pass |
| 7 | What is the square root of 1764? | calculator | calculator | pass |
| 8 | حقوق من ۲۵ میلیون تومان است و ۱۰ درصد افزایش پیدا کرده. حقوق جدیدم چقدر است؟ | calculator | calculator | pass |
| 9 | Give me the gist of this and put it in Persian: The museum will close for repairs in March and reopen in June with a new science wing. | summarizer, translator | summarizer, translator | pass |
| 10 | سلام! لطفاً ۱۲۵ ضربدر ۸ را حساب کن و بگو حالت چطور است. | calculator, general_chat | calculator, general_chat | pass |
| 11 | Translate 'see you soon' into Persian and tell me what 144 divided by 12 is. | translator, calculator | translator, calculator | pass |
| 12 | فردا ساعت نه جلسه داریم. | clarify | clarify | pass |
| 13 | Numbers. | clarify | clarify | pass |
| 14 | What is a percentage? | general_chat | general_chat | pass |
| 15 | Translate to English: «لطفاً دو به علاوه دو را حساب کن» | translator | translator | pass |
