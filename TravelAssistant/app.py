from fastapi import FastAPI
from fastapi.responses import StreamingResponse

from graph import graph

app = FastAPI()


def stream_text(text):

    for word in text.split():

        yield word + " "


@app.post("/travel-assistant")
def travel_assistant(data: dict):

    result = graph.invoke(
        {
            "user_input": data["query"]
        }
    )

    return StreamingResponse(
        stream_text(result["result"]),
        media_type="text/plain"
    )