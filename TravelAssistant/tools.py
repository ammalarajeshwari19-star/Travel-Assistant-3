from tenacity import retry
from tenacity import wait_exponential
from tenacity import stop_after_attempt
import requests
import os
from dotenv import load_dotenv
from tenacity import retry, wait_exponential, stop_after_attempt
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv()
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)
@retry(
    wait=wait_exponential(multiplier=1),
    stop=stop_after_attempt(3)
)
def search_flights(origin, destination):

    return {
        "flights": [
            {
                "airline": "Air India",
                "price": "₹45000"
            },
            {
                "airline": "Emirates",
                "price": "₹52000"
            }
        ]
    }


@retry(
    wait=wait_exponential(multiplier=1),
    stop=stop_after_attempt(3)
)
def get_weather(city):

    api_key = os.getenv("OPENWEATHER_API_KEY")

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={api_key}&units=metric"
    )

    response = requests.get(url)

    

    data = response.json()

    return {
        "city": city,
        "temperature": f"{data['main']['temp']}°C",
        "condition": data['weather'][0]['main']
    }
@retry(
    wait=wait_exponential(multiplier=1),
    stop=stop_after_attempt(3)
)
def find_attractions(city):

    prompt = f"""
    List the top 5 tourist attractions in {city}.

    Return only attraction names.
    One attraction per line.
    """

    response = llm.invoke(prompt)

    return {
        "attractions": response.content
    }