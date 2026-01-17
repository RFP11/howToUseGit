from fastapi import FastAPI
import uvicorn


app = FastAPI()
@app.get("/")
async def read_root():
    return {"Hello": "Dunia"}

@app.get("/")
async def new_end():
    return {"Hello": "BUMI"}


@app.get("/")
async def new_content():
    return {"Hello": "BUMI"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=3000, log_level="info", reload=True)