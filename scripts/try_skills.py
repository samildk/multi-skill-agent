from agent.llm import get_llm
from agent.schemas import Skill
from agent.skills import run_skill

llm = get_llm()

text = "هوش مصنوعی در سال‌های اخیر پیشرفت زیادی کرده و در پزشکی، آموزش و صنعت کاربرد پیدا کرده است."
request = f"این متن را خلاصه و به انگلیسی ترجمه کن: {text}"

summary = run_skill(Skill.SUMMARIZER, request, llm)
print(summary)
print(run_skill(Skill.TRANSLATOR, request, llm, previous=summary))
print(run_skill(Skill.TRANSLATOR, "Translate to Persian: The meeting was postponed to next Tuesday.", llm))
print(run_skill(Skill.CALCULATOR, "۱۵ درصد از ۲۴۰۰۰۰ چقدر می‌شود؟", llm))
print(run_skill(Skill.GENERAL_CHAT, "سلام، خوبی؟", llm))