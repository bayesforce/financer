from fastapi import FastAPI

app = FastAPI(title="Financer API")


@app.get("/api")
def welcome() -> dict[str, str]:
    return {"message": "Welcome to the Financer API."}
