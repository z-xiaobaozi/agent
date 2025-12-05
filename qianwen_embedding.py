import faiss
import numpy as np
from openai import OpenAI
from volcengine_provider import volcEngineChat
from langchain_core.messages import HumanMessage
from langchain_community.document_loaders import PyMuPDFLoader, TextLoader
from langchain.schema import Document  # 用于手动创建 Document 对象
# 1. 初始化 OpenAI 客户端
client = OpenAI(
    base_url="http://192.168.129.98:8002/v1",
    api_key="EMPTY"  # 任意非空
)
# testPdfLoader = PyMuPDFLoader("./public/test.pdf")
testTextLoader = TextLoader("./public/test.txt")
# file_docs = testPdfLoader.load()
file_docs = testTextLoader.load()

raw_docs = [
    "机器学习正在改变世界。",
    "用向量表征文本，用于检索与排序。",
    "北京是中国的首都",
    "中国的最一线城市是：北京上海广州"
]

# 把字符串转换为 Document 对象
manual_docs = [Document(page_content=text) for text in raw_docs]

# 合并两部分
docs = manual_docs + file_docs
# 提取文本内容
texts = [d.page_content for d in docs]
# 2. 建立知识库（文档 → 向量）
embs = client.embeddings.create(
    model="Qwen/Qwen3-Embedding-0.6B",  # 或 text-embedding-3-large
    input=texts,
    encoding_format="float" # 表示返回普通浮点数组（而非 base64 编码）
).data

# 转换成 numpy 数组
doc_vectors = np.array([e.embedding for e in embs]).astype("float32")

# 用 FAISS 建索引
dim = len(doc_vectors[0])  # 向量维度
index = faiss.IndexFlatL2(dim)
index.add(doc_vectors)

# 3. 用户提问 → embedding
query = "小明明年就上几年级"
q_emb = client.embeddings.create(
    model="Qwen/Qwen3-Embedding-0.6B",
    input=query
).data[0].embedding
q_vector = np.array([q_emb]).astype("float32")

# 4. 在向量库里检索
k = 1  # 取最相关的 1 条
D, I = index.search(q_vector, k)
retrieved_context = docs[I[0][0]]

print("检索到的上下文：", retrieved_context)

# 5. 把上下文交给 LLM 生成答案
prompt = "你是一个知识助手，必须严格根据给定资料回答问题。"
volcengine_chat_model = volcEngineChat(model_name="doubao-seed-1-6-flash-250615", temperature=0.7)
content = []

# 调用 invoke 方法
messages=[
   HumanMessage(content=[
    {"type": "text", "text": "你是一个知识助手，必须严格根据给定资料回答问题。"},
    {"type": "text", "text": f"问题：{query}\n参考资料：{retrieved_context}\n请根据资料回答。"}
])]
response_message = volcengine_chat_model.invoke(messages)

print(f"模型响应：{response_message.content}")
