# FastApi TEST
# pip install fastapi
# pip install "uvicorn[standard]"
from typing import Union
from fastapi import FastAPI
from pydantic import BaseModel
from demo1 import agent_executor
app = FastAPI()
class Item(BaseModel):
    request: str | None = None
@app.get('/')
def read_data():
  return  {"message": "hello world"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}

@app.post("/api/getAiAnswer")
def get_answer(item: Item):
  input = item.request
  print(input)
  response_message = agent_executor.invoke({"input": input})
  return  {"message": response_message['output']}