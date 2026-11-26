from langgraph.graph import StateGraph, END
from typing import TypedDict
import random

class GameState(TypedDict):
    target : int
    guess : int
    attempts : int

def make_guess(state: GameState) -> GameState:
    guess = random.randint(1,100)
    print(f"Guessing: {guess}")
    state["guess"] = guess
    state['attempts'] += 1
    return state


def check_guess(state:GameState) -> GameState:
    if state['guess'] == state['target']:
        print(f"Correct! Took {state['attempts']} attempts.")

    else:
        print("wrong, trying again...")

    return state


def decide_next(state: GameState) -> str:
    if state["guess"] == state["target"]:
        return "end"

    else:
        return "retry"


graph = StateGraph(GameState)
graph.add_node("guess",make_guess)
graph.add_node("check",check_guess)

graph.set_entry_point("guess")
graph.add_edge("guess","check")

graph.add_conditional_edges(
    "check",
    decide_next,
    {"retry": "guess", "end": END}
)

app = graph.compile()

result = app.invoke({"target":42,"guess":0,"attempts":0})
print(result)