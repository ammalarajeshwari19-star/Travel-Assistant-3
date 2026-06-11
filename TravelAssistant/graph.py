
from langgraph.graph import StateGraph
from typing import TypedDict

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
from tools import (
    search_flights,
    get_weather,
    find_attractions
)

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)


class AgentState(TypedDict):
    user_input: str
    result: str


def assistant_node(state):

    query = state["user_input"]

    flights = search_flights(
        "Hyderabad",
        "Paris"
    )

    weather = get_weather(
        "Paris"
    )

    attractions = find_attractions(
        "Paris"
    )

    prompt = f"""
User Query:
{query}

Flights:
{flights}

Weather:
{weather}

Attractions:
{attractions}

Create a travel plan for the user.
"""

    response = llm.invoke(prompt)

    return {
        "result": response.content
    }
builder = StateGraph(AgentState)

builder.add_node(
    "assistant",
    assistant_node
)

builder.set_entry_point(
    "assistant"
)

graph = builder.compile()