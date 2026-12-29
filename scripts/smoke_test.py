import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv(".env")
llm = ChatOpenAI(
    model=os.environ["MODEL_NAME"],
    api_key=os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1",
    temperature=0,
    max_retries=5,
)
for prompt in [
    "سلام! حالت چطوره؟",
    "Translate to Persian: The meeting was postponed to next Tuesday.",
    "این متن را در یک جمله خلاصه کن: هوش مصنوعی در سال‌های اخیر پیشرفت زیادی کرده و در پزشکی، آموزش و صنعت کاربرد پیدا کرده است.",
    'Which skills are needed: "این متن را خلاصه و به انگلیسی ترجمه کن"? Options: summarizer, translator, calculator, chat. Reply only with JSON like {"skills": []}.',
]:
    print(">", prompt)
    print(llm.invoke(prompt).content, "\n")
