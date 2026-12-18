from fastapi import FastAPI

app = FastAPI(title="PromptGuard")


@app.get("/health")
def health():
    return {"status": "ok"}