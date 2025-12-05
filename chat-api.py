# FastApi TEST
# pip install fastapi
# pip install "uvicorn[standard]"
from typing import Union, List
from fastapi import FastAPI, UploadFile, File, Form
from pydantic import BaseModel
# from demo1 import agent_executor
import uvicorn
app = FastAPI()
class Item(BaseModel):
    request: str | None = None
@app.get('/')
def read_data():
  return  {"message": "hello world"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}

@app.post("/api/process_media")
def get_answer_media(text: str = Form(''), files: List[UploadFile] = File(None)):
  """
    媒体处理主入口：
    1) 保存文件或直接转发到已有的 media processing API
    2) 调用已有的分析 API（视频分片、OCR、指纹/人脸检测等），汇总多结果
    3) 将汇总结果与用户问题一起发给 LLM 获得最终回答
    返回格式示例:
    { apiResults: [ {type:'ocr', content:'...'}, ... ], llmAnswer: '...' }
  """
  api_results = []
  if files:
    for f in files:
      api_results.append({'type': 'file_received', 'filename': f.filename})
  # 在这里进行文件保存或调用第三方处理
  # response_message = agent_executor.invoke({"input": text})
  # return  {"message": response_message['output']}
  return {'apiResults': api_results, 'llmAnswer': ""}

@app.post("/api/retrieve_video")
def get_answer_video(text: str = Form('')):
   return {'apiResults': text, 'llmAnswer': ""}


if __name__ == '__main__':
  uvicorn.run('app:app', host='0.0.0.0', port=8000, reload=True)