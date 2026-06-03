from fastapi import FastAPI
from routes.generate import router

app=FastAPI(
    title="AppCompiler AI"
)

app.include_router(router)

@app.get("/")
def root():

    return {
        "message":"AppCompiler running"
    }
