from graph import graph

result = graph.invoke(
    {
        "user_input":
        "I want to travel from Hyderabad to Paris next week"
    }
)

print(result["result"])