from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return "Hello Buddy, Welcome to FastAPI"


@app.get("/greeting")
def greeting():
    return "Accpet my greeting and greet back to me"