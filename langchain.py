from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models import ChatZhipuAI
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import List  # 从 typing 模块导入 List
import os
from dotenv import load_dotenv, find_dotenv
# load_dotenv(find_dotenv())

# os.environ.get("api_key")
# 2. 初始化模型（Chat 模型，支持多轮对话）
llm = ChatZhipuAI(
    model="glm-4.5-flash",  # 模型名称
    temperature=0.7,  # 随机性（0-1，0 表示确定性输出）
    max_tokens=1024,  # 最大输出 tokens
)


# 1. 定义期望的数据结构l
class PersonInfo(BaseModel):
    """用于存储个人信息的数据结构。"""

    name: str = Field(description="人物姓名")
    age: int = Field(description="人物年龄")
    skills: List[str] = Field(description="技能列表")


# 2. 基于 Pydantic 模型，创建解析器
parser = PydanticOutputParser(pydantic_object=PersonInfo)

# 3. 创建提示模板，注入格式指令
prompt = PromptTemplate(
    template="请根据以下文本提取信息。\n{format_instructions}\n{text}\n",
    input_variables=["text"],
    partial_variables={"format_instructions": parser.get_format_instructions()},
)

# 4. 创建处理链 (假定 llm 已被初始化)
chain = prompt | llm | parser

# 5. 执行调用
text = "charles今年23岁，他熟练使用大模型相关技术，比如langchain和llamaindex"
result = chain.invoke({"text": text})

# 6. 打印结果
print(result)
# name='张三' age=30 skills=['Python', 'Go语言']
