# 用户问题
#    ↓
# AgentExecutor（执行器）
#    ↓
# LLMSingleActionAgent（智能体）
#    ↓
# 可调用工具：
#    ├─ RAG 检索工具（从向量数据库检索内容）
#    ├─ 其他工具（如计算、搜索等）
#    ↓
# 返回回答（结合历史对话 + 检索结果）
import re
import faiss
import numpy as np
from langchain.docstore.document import Document
from openai import OpenAI
from langchain.agents import (
    AgentExecutor, # Agent 执行器
    AgentOutputParser, # 输出解析器
    LLMSingleActionAgent, # 单步Agent
    Tool, # 工具封装
)
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import LLMChain
from langchain_core.agents import AgentAction, AgentFinish

from volcengine_provider import volcEngineChat
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate

# ============ 混合切分函数 ============
def mixed_split_text(text, max_len=300, overlap=50):
    """
    混合策略切分：
    1. 按句子边界切分
    2. 每段不超过 max_len
    3. 保留 overlap 字符
    """
    # 按句号/问号/感叹号切分
    sentences = re.split(r'(?<=[。！？])', text)
    chunks = []
    current = ""

    for s in sentences:
        if len(current) + len(s) <= max_len:
            current += s
        else:
            chunks.append(current)
            # 重叠处理
            current = current[-overlap:] + s if overlap > 0 else s

    if current:
        chunks.append(current)

    return chunks
# 构建知识库（RAG 检索工具部分）
doc_text = '''
  LangChain 是一个用于构建基于大语言模型的应用的框架。
  RAG（检索增强生成）可以通过检索知识库提升问答的准确性。
  Chroma 是一个轻量级的本地向量数据库。
'''
docs = mixed_split_text(doc_text, max_len=30, overlap=10)
print('切分后的段落：',docs)

client = OpenAI(
    base_url="http://192.168.129.98:8002/v1",
    api_key="EMPTY"  # 任意非空
)
embs = client.embeddings.create(
    model="Qwen/Qwen3-Embedding-0.6B",
    input=docs,
    encoding_format="float"
).data

doc_vectors = np.array([e.embedding for e in embs]).astype("float32")

dim = len(doc_vectors[0])  # 向量维度
index = faiss.IndexFlatL2(dim)
index.add(doc_vectors)

def rag_search(query: str):
  q_emb = client.embeddings.create(
      model="Qwen/Qwen3-Embedding-0.6B",
      input=query
  ).data[0].embedding
  q_vector = np.array([q_emb]).astype("float32")

  k = 1  # 取最相关的 1 条
  D, I = index.search(q_vector, k)
  retrieved_context = docs[I[0][0]]
  return f"检索结果:\n{retrieved_context}"

# =============================
# 2️⃣ 定义工具（Agent可调用）
# =============================
tools = [
    Tool(
        name="RAGSearch",
        func=rag_search,
        description="用于从知识库中检索相关信息"
    )
]
# =============================
# 3️⃣ 定义Prompt模板
# =============================
template = """你是一个智能问答助手，可以使用以下工具：
RAGSearch

对话历史：
{chat_history}

用户的问题：{input}

请根据需要：
- 分析是否要调用工具；
- 如果需要，请执行合适的工具；
- 最后总结出清晰简洁的答案。

你的推理过程：
"""
prompt = PromptTemplate(
    template=template,
    input_variables=["input", "chat_history"]
)
# =============================
# 4️⃣ 定义输出解析器
# =============================
class RAGOutputParser(AgentOutputParser):
    def parse(self, text: str):
        # 简单解析输出中的“Action”指令
        match = re.search(r"Action: (.*)", text)
        if match:
            action = match.group(1).strip()
            return AgentAction(tool=action, tool_input="RAG", log=text)
        return AgentFinish(return_values={"output": text}, log=text)
# =============================
# 5️⃣ 创建LLMChain + Agent + Memory
# =============================
volcengine_chat_model = volcEngineChat(
    model_name="doubao-seed-1-6-flash-250615",
    temperature=0.7,
)
llm_chain = LLMChain(llm=volcengine_chat_model, prompt=prompt)
agent = LLMSingleActionAgent(
    llm_chain=llm_chain, 
    output_parser=RAGOutputParser(),
    stop=["\nObservation:"],
    allowed_tools=[tool.name for tool in tools],
)
# 使用Memory记录上下文
memory = ConversationBufferMemory(
    memory_key="chat_history", 
    return_messages=False)

agent_executor = AgentExecutor(agent=agent, tools=tools,memory=memory, verbose=True)
if __name__ == "__main__":
    questions = [
        "什么是LangChain？",
        "它和RAG有什么关系？",
        "那Chroma是用来干什么的？"
        ]
    for q in questions:
        print(f"\n用户问题: {q}")
        response_message = agent_executor.invoke({"input": q})
        print("最终结果:", response_message["output"])