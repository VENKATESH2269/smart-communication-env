from fastapi import FastAPI
from app.env import MessageEnv

app = FastAPI()

env = MessageEnv()

@app.post("/reset")
def reset():
    state = env.reset()
    return state.dict()

@app.post("/step")
def step(action: str):
    state, reward, done, _ = env.step(action)
    return {
        "state": state.dict(),
        "reward": reward,
        "done": done
    }

@app.get("/state")
def get_state():
    return env.get_state().dict()