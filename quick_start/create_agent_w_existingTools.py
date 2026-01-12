from llama_index.tools.yahoo_finance import YahooFinanceToolSpec

from dotenv import load_dotenv
import os
load_dotenv()

# from llama_index.llms.openai import OpenAI
from llama_index.llms.google_genai import GoogleGenAI
from llama_index.core.agent.workflow import FunctionAgent


def multiply(a: float, b: float) -> float:
    """Multiply two numbers and returns the product"""
    return a * b

def add(a: float, b: float) -> float:
    """Add two numbers and returns the sum"""
    return a + b

finance_tools = YahooFinanceToolSpec().to_tool_list()

finance_tools.extend([multiply, add])

llm = GoogleGenAI(
    model="gemini-2.5-flash",
    api_key=os.getenv("GOOGLE_API_KEY"),  # uses GOOGLE_API_KEY env var by default
)

workflow = FunctionAgent(
    name="Agent",
    description="Useful for performing financial operations.",
    llm=llm,
    tools=finance_tools,
    system_prompt="You are a helpful assistant.",
)


async def main():
    response = await workflow.run(
        user_msg="What's the current stock price of NVIDIA?"
    )
    print(response)


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())