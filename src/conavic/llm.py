from langchain_openai import ChatOpenAI
from langchain.messages import SystemMessage, HumanMessage, AIMessage
from typing import Optional
import os
from dotenv import load_dotenv
from langchain_core.tools import Tool

load_dotenv()

llm = ChatOpenAI(
    model_name="gemini-search", 
    openai_api_key=os.getenv("OPENAI_API_KEY"),
    openai_api_base=os.getenv("OPENAI_API_BASE")
)

def call_llm(
        prompt: str | HumanMessage,
        system_prompt: Optional[str] = "You are a helpful assistant.",
        tools: list[Tool] = None
    ) -> AIMessage:

    conversation = []

    if system_prompt:
        system_msg = SystemMessage(content=system_prompt)
        conversation.append(system_msg)

    if type(prompt) == str:
        human_msg = HumanMessage(content=prompt)
    elif isinstance(prompt, HumanMessage):
        human_msg = prompt
    else:
        raise ValueError("Invalid prompt type. Must be str or HumanMessage.")

    conversation.append(human_msg)

    model = llm

    if tools:
        model = llm.bind_tools(tools)

    try:
        return model.invoke(conversation)
    except Exception as e:
        print(f"Error invoking LLM: {e}")
