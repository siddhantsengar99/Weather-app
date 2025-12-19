from main import get_weather
from rag import get_pdf_answer

def process_query(query):
    print(f"Received query: {query}")
    
    if "weather" in query.lower():
        print("Route: WEATHER")
        words = query.lower().replace("weather", "").replace("in", "").replace("of", "").strip()
        if words:
            city = words.split()[0].title() if words else None
            if city:
                return get_weather(city)
        return "Please specify a city. Example: 'weather in London'"
    else:
        print("Route: PDF")
        return get_pdf_answer(query)