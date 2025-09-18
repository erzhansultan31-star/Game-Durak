from fastapi import FastAPI
import random

app = FastAPI()

SUITS = ["♥", "♦", "♠", "♣"]
RANKS = ["6","7","8","9","10","J","Q","K","A"]

deck = [f"{r}{s}" for s in SUITS for r in RANKS]
random.shuffle(deck)

hands = {"me": [deck.pop() for _ in range(6)]}
trump = deck[-1]

@app.get("/")
def root():
    return {"msg": "Durak backend жұмыс істеп тұр!"}

@app.get("/state")
def get_state():
    return {"trump": trump, "myHand": hands["me"]}