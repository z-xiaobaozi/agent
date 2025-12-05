import re
from typing import List, Union
import base64
from PIL import Image
from langchain.agents import (
    AgentExecutor, # Agent 执行器
    AgentOutputParser, # 输出解析器
    LLMSingleActionAgent, # 单步Agent
    Tool, # 工具封装
)
from langchain.chains import LLMChain
from langchain.prompts import StringPromptTemplate
from langchain_core.agents import AgentAction, AgentFinish

from volcengine_provider import volcEngineChat
from langchain.memory import ConversationBufferMemory
from langchain_core.messages import HumanMessage

def add_numbers(a: int, b: int) -> int:
    return a + b
def multiply_numbers(a: int, b: int) -> int:
    return a * b
def get_image_size(image_path: str) -> str:
    """
        返回图片的尺寸 (width, height)
        :param image_path: 图片路径
    """
    with Image.open(image_path) as img:
        width, height = img.size
        mode = img.mode
        return f"图片尺寸为 {width}x{height}，颜色模式为 {mode}"

def get_image_info(image_path: str) -> str:
    """
        返回图片描述
    """
    with open(image_path, "rb") as f:
        b64_img = base64.b64encode(f.read()).decode("utf-8")

    prompt = "用生动的语言描述一下图片中的内容，着重关注其中宠物的表情和动作，仅返回相关描述。"
    messages= [
        HumanMessage(content=[
            {"type": "text", "text": prompt},
            {"type": "image", "image": {"url": f"data:image/jpeg;base64,{b64_img}",
                                        "detail": "high"}}
        ])
    ]
    response = volcengine_chat_model.invoke(messages)
    # print(response, '图片----------')
    return response.content

# 封装成 LangChain Tool
add_tool = Tool(
    name="AddNumbers",
    func=lambda x: add_numbers(*map(int, x.split(","))),  # LangChain 的输入通常是字符串
    description="输入两个整数，用逗号分隔，返回它们的和"
)
multiply_tool = Tool(
    name="MultiplyNumbers",
    func=lambda x: multiply_numbers(*map(int, x.split(","))),
    description="输入两个整数，用逗号分隔，返回它们的积",
)
get_image_size_tool = Tool(
    name="GetImageSize",
    func=get_image_size,
    description="输入图片路径，返回图片的尺寸和颜色模式"
)
get_image_info_tool = Tool(
    name="GetImageInfo",
    func=get_image_info,
    description="输入图片路径，使用AI生成图片的自然语言描述"
)
tools = [
    add_tool,
    multiply_tool,
    get_image_size_tool,
    get_image_info_tool
]
# prompt 模版
# ReAct 格式，按照 “Thought → Action → Observation → Thought → … → Final Answer” 的链路进行推理
template = """
你是一个强大的 AI 助手。
{chat_history}
你有以下工具可以使用：  

{tools}

请严格按照以下格式来思考和回答（注意格式必须一致）：  

Question: 用户输入的问题  
Thought: 你对该问题的思考  
Action: 你决定采取的工具动作，必须是 [{tool_names}] 中的一个  
Action Input: 传递给工具的输入内容（图片工具必须传入图片路径，例如 img/90.jpg）

... （可以重复多次 Thought/Action/Action Input）  

当你已经通过工具获得足够信息后，请继续：  
Thought: 我现在已经知道最终答案  
Final Answer: 给用户的最终自然语言答案  

注意：
- Action 必须严格使用工具名，不要翻译成中文。
- Action Input 对于图片工具必须直接使用图片路径。
- 不要一次性输出 Final Answer，必须等工具调用后再输出。

现在开始：  

Question: {input}  
{agent_scratchpad}"""
##### 提示词中要注意模型会自己生成了 Observation: 的内容，而不是等待工具结果。
# 定义严格的输出格式
class CustomPromptTemplate(StringPromptTemplate):
    # The template to use
    template: str
    # The list of tools available
    tools: List[Tool]

    def format(self, **kwargs) -> str:
        # (Action, Observation) 的历史记录
        # Format them in a particular way
        intermediate_steps = kwargs.pop("intermediate_steps")
        thoughts = ""
        for action, observation in intermediate_steps:
            thoughts += action.log
            print(observation, 'observation-------------')
            thoughts += f"\nObservation: {observation}\nThought: "
        # 设置agent_scratchpad：中间推理过程
        kwargs["agent_scratchpad"] = thoughts
        # Create a tools variable from the list of tools provided
        kwargs["tools"] = "\n".join(
            [f"{tool.name}: {tool.description}" for tool in self.tools]
        )
        # Create a list of tool names for the tools provided
        kwargs["tool_names"] = ", ".join([tool.name for tool in self.tools])
        return self.template.format(**kwargs)
    
prompt = CustomPromptTemplate(
    template=template,
    tools=tools,
    # This omits the `agent_scratchpad`, `tools`, and `tool_names` variables because those are generated dynamically
    # This includes the `intermediate_steps` variable because that is needed
    input_variables=["input", "intermediate_steps", "chat_history"],
)
# 输出解析，把大模型的输出解析成 AgentAction 或 AgentFinish
class CustomOutputParser(AgentOutputParser):
    def parse(self, llm_output: str) -> Union[AgentAction, AgentFinish]:
        """
        解析 LLM 输出:
        - 如果包含 'Final Answer:'，就返回 AgentFinish
        - 否则解析 Action 和 Action Input
        """
        # print(">>> RAW LLM OUTPUT:\n", llm_output)
        if "Final Answer:" in llm_output:
            return AgentFinish(
                # Return values is generally always a dictionary with a single `output` key
                # It is not recommended to try anything else at the moment :)
                return_values={"output": llm_output.split("Final Answer:")[-1].strip()},
                log=llm_output,
            )
        # 提取 action and action input
        # regex = r"Action: (.*?)[\n]*Action Input:[\s]*(.*)"
        # regex = r"Action: (.*?)\nAction Input:\s*(.*?)(?:\n|$)"
        regex = r"Action\s*:\s*(.*?)\s*[\r\n]+Action\s*Input\s*:\s*(.*)"

        match = re.search(regex, llm_output, re.DOTALL)
        if not match:
            raise ValueError(f"Could not parse LLM output: `{llm_output}`")
        action = match.group(1).strip()
        action_input = match.group(2)
        # 如果后面跟了 Observation/Final Answer，先截断
        action_input = action_input.split("Observation:")[0].split("Final Answer:")[0].strip()
        # Return the action and action input
        # print(">>> PARSED ACTION:", action, "INPUT:", action_input)
        return AgentAction(
            tool=action, tool_input=action_input, log=llm_output
        )
    
output_parser = CustomOutputParser()
# ========== 1. 初始化大模型 ==========
volcengine_chat_model = volcEngineChat(
    model_name="doubao-seed-1-6-flash-250615",
    temperature=0.7,
)
# ==================== 2. 初始化自定义 LLM [Prompt + LLM]====================
llm_chain = LLMChain(llm=volcengine_chat_model, prompt=prompt)
# ==================== 3. 构建 ReAct Agent [决定要干什么]===================
agent = LLMSingleActionAgent(
    llm_chain=llm_chain, 
    output_parser=output_parser,
    stop=["\nObservation:"],
    allowed_tools=[tool.name for tool in tools],
)
# 使用Memory记录上下文
memory = ConversationBufferMemory(
    memory_key="chat_history", 
    return_messages=False)
# ==================== 4. 构建 AgentExecutor，形成可执行的智能体 [调用工具、使用记忆等]====================
agent_executor = AgentExecutor(agent=agent, tools=tools,memory=memory, verbose=True)
if __name__ == "__main__":
    questions = [
            # "请帮我计算 128 和 256 的和",
            # "请你充当稿件审核师，帮我看看'''号里的内容有没有错别字，如果有的话帮我纠正下。'''今天班级里的学生和老实要去哪里玩'''",
            # "前面对话中找出了错别字，请帮我修正这句话并给出",
            # "请获取图片 img/1.jpg 的尺寸",
            "请用AI描述下这张图片",
            
        ]

    for q in questions:
        print(f"\n用户问题: {q}")
        print(agent_executor.agent.llm_chain.prompt)
        print(memory.load_memory_variables({})) # memory 数据

        response_message = agent_executor.invoke({"input": q})
        print("最终结果:", response_message["output"])

