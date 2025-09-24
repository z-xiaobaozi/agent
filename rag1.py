# from langchain.document_loaders import PyPDFLoader, UnstructuredFileLoader
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_openai import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from volcengine_provider import volcEngineChat, volcEngineEmbedding
# 加载PDF
pdf_loader = PyPDFLoader("manual.pdf")
docs_pdf = pdf_loader.load()

# 加载文本文件
txt_loader = TextLoader("notes.txt", encoding="utf-8")
docs_txt = txt_loader.load()

docs = docs_pdf + docs_txt

# 使用多模态Embedding（文本+图片都支持）
embeddings = volcEngineEmbedding()

# 建立向量数据库
vectorstore = FAISS.from_documents(docs, embeddings)

retriever = vectorstore.as_retriever()

query = "海鑫智圣是什么？主要运营什么方向？"

# 检索相关文档
retrieved_docs = retriever.get_relevant_documents(query)

# 拼接上下文
context = "\n".join([doc.page_content for doc in retrieved_docs])
prompt = f"已知以下文档内容：\n{context}\n\n问题：{query}\n请用简洁中文回答。"

# LLM 生成答案
llm = volcEngineChat(model_name="doubao-seed-1-6-flash-250615", temperature=0.7)

response = llm.invoke(prompt)
print("答案：", response.content)
