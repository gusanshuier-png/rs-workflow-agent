# 导入 Python 标准库 os，用来读取环境变量
import os
# 从 python-dotenv 导入 load_dotenv，用来加载 .env 文件中的配置
from dotenv import load_dotenv
# 从 langchain_openai 导入 ChatOpenAI，用来创建聊天大模型客户端
from langchain_openai import ChatOpenAI
# 从 langchain_core.prompts 导入 ChatPromptTemplate，用来构造聊天提示词模板
from langchain_core.prompts import ChatPromptTemplate

# 加载当前项目中的 .env 文件，让其中的变量可被 os.getenv 读取
load_dotenv()

# 读取 OpenAI API Key
api_key = os.getenv("OPENAI_API_KEY")
# 读取 OpenAI 兼容接口的基础地址；如果不配置，通常使用默认官方地址
base_url = os.getenv("OPENAI_BASE_URL")
# 读取模型名称；如果 .env 中没有 LLM_MODEL，则默认使用 gpt-4o-mini
model = os.getenv("LLM_MODEL", "gpt-4o-mini")

# 如果没有读取到 API Key，则立即报错并提示先配置 .env 文件
if not api_key:
    raise ValueError("OPENAI_API_KEY is not set. Please create a .env file first.")

# 创建一个聊天模型实例，后续将通过它向大模型发送请求
llm = ChatOpenAI(
    # 指定要调用的模型名称
    model=model,
    # 传入 API Key 进行身份认证
    api_key=api_key,
    # 可选：传入自定义接口地址，适配代理或兼容 OpenAI 协议的服务
    base_url=base_url,
    # 将温度设为 0，让回答更稳定、可重复，适合测试脚本
    temperature=0
)

# 构造聊天提示词模板，包含 system 和 user 两类消息
prompt = ChatPromptTemplate.from_messages([
    # system 消息用于告诉模型它应该扮演什么角色
    ("system", "You are an assistant for remote sensing workflow generation."),
    # user 消息是真正提交给模型的问题
    ("user", "Explain what an L1A to L2A workflow means in one sentence.")
])

# 使用 LangChain 的管道语法把“提示词模板”和“模型”串成一条调用链
chain = prompt | llm

# 执行这条链；这里传入空字典，是因为当前提示词模板中没有变量占位符
response = chain.invoke({})

# 打印模型返回的文本内容
print(response.content)
