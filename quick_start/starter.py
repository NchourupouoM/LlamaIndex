import asyncio
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.llms.openai import OpenAI
from llama_index.llms.gemini import Gemini
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

import os
from dotenv import load_dotenv
load_dotenv()


# create a RAG tools using llamaIndex
documents = SimpleDirectoryReader('data').load_data()
index = VectorStoreIndex.from_documents(documents)
query_engine = index.as_query_engine()


#define a simple calculator tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together."""
    return a * b


async def search_documents(query: str) -> str:
    """
    useful for answering natural language about an pernal essay written by mohamed.
    
    :param query: The user query to search for.
    :type query: str
    :return: The search results.
    :rtype: str
    """
    response = await query_engine.aquery(query)
    return str(response)


# create an agent workflow with the calculator tool
agent = FunctionAgent(
    tools=[multiply , search_documents],
    llm="gemini-1.5-flash",
    system_prompt="""You are a helpful assistant that can perform calculations
    and search through documents to answer questions.""",
)

async def main():
    # run the agent with a user query
    response = await agent.run("What did the author do in college? Also, what's 7 * 8?")
    print(response)


if __name__ == "__main__":
    asyncio.run(main())

