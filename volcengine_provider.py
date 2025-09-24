import os
from typing import Any, List, Optional, Iterator, Dict
import base64

# 导入火山引擎大模型SDK
from volcenginesdkarkruntime import Ark

# 导入 LangChain 的核心类
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import (
    AIMessage, # AIMessage也是LangChain的标准消息类型之一，它包含了模型的响应。 
    BaseMessage,
    HumanMessage, # HumanMessage是用户输入，它是LangChain的标准消息类型之一。
    SystemMessage, #  SystemMessage是系统提示。
)
from langchain_core.outputs import ChatGeneration, ChatResult 
from langchain_core.callbacks.manager import CallbackManagerForLLMRun

def encode_image(video_image):
    with open(video_image, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

# 定义一个继承自 BaseChatModel 的自定义类
class volcEngineChat(BaseChatModel):
    """火山引擎大模型 chat.completions 接口的自定义封装"""

    # 类的属性，用于存储模型的配置信息
    model_name: str = "doubao-seed-1-6-flash-250615"
    base_url: str = "https://ark.cn-beijing.volces.com/api/v3"
    api_key: Optional[str] = os.getenv('ARK_API_KEY')
    temperature: float = 0.0
    max_tokens: int = 500
    tools: Optional[List[Dict[str, Any]]] = None

    # 初始化客户端，可以在这里传入其他参数
    # 如果你不想每次都创建新的客户端，可以设置为单例模式
    _client: Any = None

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if not self._client:
            # 延迟初始化客户端，确保 api_key 等参数已经就绪
            self._client = Ark(base_url=self.base_url, api_key=self.api_key)

    @property
    def _llm_type(self) -> str:
        """返回 LLM 的类型"""
        return "volcengine_chat"

    @property
    def _identifying_params(self) -> Dict[str, Any]:
        """返回用于识别 LLM 的参数，便于序列化"""
        return {
            "model_name": self.model_name,
            "base_url": self.base_url,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
        }

    # 核心方法：实现模型调用逻辑
    def _generate(
        self,
        messages: List[BaseMessage],
        stop: Optional[List[str]] = None,
        run_manager: Optional[CallbackManagerForLLMRun] = None,
        **kwargs: Any,
    ) -> ChatResult:
        """
        接收 LangChain 的消息列表，调用火山引擎的 API，并返回 ChatResult。
        """
        # 1. 将 LangChain 消息对象列表转换为火山引擎所需的字典列表
        volcengine_messages = self._convert_messages_to_dicts(messages)

        # 2. 调用火山引擎的 API
        try:
            response = self._client.chat.completions.create(
                model=self.model_name,
                messages=volcengine_messages,
                temperature=self.temperature,
                max_tokens=self.max_tokens,
                thinking={"type": "disabled"},
                # 还可以传入其他参数，例如 stop_sequences
                # 如果 stop 参数有值，可以在这里使用
                # stop=stop,
            )
            
            # 3. 从 API 响应中提取内容并转换为 LangChain 的 AIMessage
            content = response.choices[0].message.content
            output_token = response.usage.completion_tokens
            input_token = response.usage.prompt_tokens
            print(output_token, input_token, '-----结果---------')
            # 创建 AIMessage 对象
            ai_message = AIMessage(content=content) # content是模型的响应。以及一些与响应相关的元数据。
            
            # 4. 将 AIMessage 封装到 ChatGeneration 中
            generation = ChatGeneration(message=ai_message)
            
            # 5. 创建 llm_output 字典，并添加 Token 统计
            llm_output = {
                "input_token": input_token,
                "output_token": output_token,
                "model_name": self.model_name
            }
            
            # 6. 返回 ChatResult，同时传入 generations 和 llm_output
            return ChatResult(generations=[generation], llm_output=llm_output)

        except Exception as e:
            # 处理 API 调用失败的情况
            raise ValueError(f"火山引擎 API 调用失败: {e}")

    # 辅助方法：转换消息格式
    def _convert_messages_to_dicts(self, messages: List[BaseMessage]) -> List[Dict[str, str]]:
        """将 LangChain 的 BaseMessage 列表转换为火山引擎 SDK 所需的字典列表"""
        volcengine_messages = []
        for message in messages:
            if isinstance(message, HumanMessage):
                # LangChain 的 content 可能是字符串或列表
                # 如果是列表，需要遍历并转换每个多模态部分
                if isinstance(message.content, list):
                    content_parts = []
                    for item in message.content:
                        if isinstance(item, dict):
                            if item["type"] == "text":
                                content_parts.append({"type": "text", "text": item["text"]})
                            elif item["type"] == "image":
                                # 这里根据你的 SDK 要求进行转换
                                # 假设你的SDK也需要一个字典
                                content_parts.append({"type": "image_url", "image_url": item["image"]})
                            elif item["type"] == "video":
                                # 这里根据你的 SDK 要求进行转换
                                # 假设你的SDK也需要一个字典
                                content_parts.append({"type": "video_url", "video_url": item["video"]})
                            # ... 处理其他多模态类型，如 video_url ...
                    volcengine_messages.append({"role": "user", "content": content_parts})
                else: # content 是字符串
                    volcengine_messages.append({"role": "user", "content": [{"type": "text", "text": message.content}]})
            elif isinstance(message, AIMessage):
                volcengine_messages.append({"role": "assistant", "content": message.content})
            elif isinstance(message, SystemMessage):
                volcengine_messages.append({"role": "system", "content": message.content})
            # 如果有其他消息类型，可以继续在这里添加转换逻辑
            else:
                raise ValueError(f"不支持的消息类型: {type(message)}")
        return volcengine_messages


class volcEngineEmbedding:
    api_key: Optional[str] = os.getenv('ARK_API_KEY')
    base_url: str = "https://ark.cn-beijing.volces.com/api/v3"
    def __init__(self, model="embeddings-pro-001", api_key=api_key, base_url=base_url):
        self.client = Ark(base_url=base_url, api_key=api_key)
        self.model = model

    def embed_documents(self, texts):
        return [self.client.embeddings.create(model=self.model, input=t).data[0].embedding for t in texts]

    def embed_query(self, text):
        return self.client.embeddings.create(model=self.model, input=text).data[0].embedding


if __name__ == "__main__":

    # 实例化你的自定义模型
    # 你可以在这里覆盖默认参数，比如 model_name
    volcengine_chat_model = volcEngineChat(model_name="doubao-seed-1-6-flash-250615", temperature=0.7)


    # 构建多模态输入
    image_path = "img/1.jpg"
    content = []
    prompt = "用生动的语言描述一下视频中的内容，着重关注其中宠物的表情和动作，仅返回相关描述。"

    # 创建 LangChain 的消息列表
    messages = [
        HumanMessage(content=[
            {"type": "text", "text": prompt},
            {"type": "image", "image": {"url": f"data:image/jpeg;base64,{encode_image(image_path)}",
                                        "detail": "high"}}
        ])
    ]

    # 调用 invoke 方法
    response_message = volcengine_chat_model.invoke(messages)
    print(f"模型响应：{response_message.content}")
    print(response_message.response_metadata["input_token"])
    print(response_message.response_metadata["output_token"])
