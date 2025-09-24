import re
from typing import List, Union

from langchain.agents import (
    AgentExecutor,
    AgentOutputParser,
    LLMSingleActionAgent,
    Tool,
)
from langchain.chains import LLMChain
from langchain.prompts import StringPromptTemplate
from langchain_core.agents import AgentAction, AgentFinish
from volcengine_provider import volcEngineChat
def add_numbers(a: int, b: int) -> int:
    return a + b

# 封装成 LangChain Tool
add_tool = Tool(
    name="AddNumbers",
    func=lambda x: add_numbers(*map(int, x.split(","))),  # LangChain 的输入通常是字符串
    description="输入两个整数，用逗号分隔，返回它们的和"
)
tools = [
    add_tool,
    # Tool(
    #     name="PropertyLookup",
    #     func=(lambda x: vocab_lookup(x, entity_type="property")),
    #     description="useful for when you need to know the p-number for a property",
    # ),
    # Tool(
    #     name="SparqlQueryRunner",
    #     func=run_sparql,
    #     description="useful for getting results from a wikibase",
    # ),
]

# Set up the base template
template = """
你是一个强大的 AI 助手。  
你有以下工具可以使用：  

{tools}

请严格按照以下格式来思考和回答（注意格式必须一致）：  

Question: 用户输入的问题  
Thought: 你对该问题的思考  
Action: 你决定采取的工具动作，必须是 [{tool_names}] 中的一个  
Action Input: 传递给工具的输入内容  
Observation: 工具的输出结果  
... （可以重复多次 Thought/Action/Action Input/Observation）  
Thought: 我现在已经知道最终答案  
Final Answer: 给用户的最终自然语言答案  

现在开始：  

Question: {input}  
{agent_scratchpad}"""

class CustomPromptTemplate(StringPromptTemplate):
    # The template to use
    template: str
    # The list of tools available
    tools: List[Tool]

    def format(self, **kwargs) -> str:
        # Get the intermediate steps (AgentAction, Observation tuples)
        # Format them in a particular way
        intermediate_steps = kwargs.pop("intermediate_steps")
        thoughts = ""
        for action, observation in intermediate_steps:
            thoughts += action.log
            thoughts += f"\nObservation: {observation}\nThought: "
        # Set the agent_scratchpad variable to that value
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
    input_variables=["input", "intermediate_steps"],
)
class CustomOutputParser(AgentOutputParser):
    def parse(self, llm_output: str) -> Union[AgentAction, AgentFinish]:
        # Check if agent should finish
        if "Final Answer:" in llm_output:
            return AgentFinish(
                # Return values is generally always a dictionary with a single `output` key
                # It is not recommended to try anything else at the moment :)
                return_values={"output": llm_output.split("Final Answer:")[-1].strip()},
                log=llm_output,
            )
        # Parse out the action and action input
        regex = r"Action: (.*?)[\n]*Action Input:[\s]*(.*)"
        match = re.search(regex, llm_output, re.DOTALL)
        if not match:
            raise ValueError(f"Could not parse LLM output: `{llm_output}`")
        action = match.group(1).strip()
        action_input = match.group(2)
        # Return the action and action input
        return AgentAction(
            tool=action, tool_input=action_input.strip(" ").strip('"'), log=llm_output
        )
    
output_parser = CustomOutputParser()
volcengine_chat_model = volcEngineChat(model_name="doubao-seed-1-6-flash-250615", temperature=0.7)
# messages = [
#     HumanMessage(content=[
#         {"type": "text", "text": prompt},
#         {"type": "image", "image": {"url": f"data:image/jpeg;base64,{encode_image(image_path)}",
#                                     "detail": "high"}}
#     ])
# ]

# 调用 invoke 方法
# response_message = volcengine_chat_model.invoke(messages)
# print(f"模型响应：{response_message.content}")
# print(response_message.response_metadata["input_token"])
# print(response_message.response_metadata["output_token"])

llm_chain = LLMChain(llm=volcengine_chat_model, prompt=prompt)
tool_names = [tool.name for tool in tools]
agent = LLMSingleActionAgent(
    llm_chain=volcengine_chat_model,
    output_parser=output_parser,
    stop=["\nObservation:"],
    allowed_tools=tool_names,
)
agent_executor = AgentExecutor.from_agent_and_tools(
    agent=agent, tools=tools, verbose=True
)
agent_executor.run("请帮我计算 128 和 256 的和")