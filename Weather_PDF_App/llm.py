from langchain_openai import ChatOpenAI
from langsmith import traceable

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, max_tokens=500)

@traceable
def generate_pdf_answer(context: str, query: str) -> str:
    prompt = f"Using the following context, answer the question:\n\nContext: {context}\n\nQuestion: {query}"
    answer = llm.invoke(prompt).content
    return answer

@traceable
def generate_weather_response(weather_data: dict, query: str) -> str:
    prompt = f"Using the following weather data, answer the question:\n\nWeather Data: {weather_data}\n\nQuestion: {query}"
    answer = llm.invoke(prompt).content
    return answer
