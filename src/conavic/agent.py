from typing import Optional
import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from conavic.prompts import SYSTEM_PROMPT   
from conavic.utilis.tools import web_fetch, web_search 
from typing import Any


load_dotenv()

llm = ChatOpenAI(
    model_name="gpt-oss-120b", 
    openai_api_key=os.getenv("CEREBAS_API_KEY"),
    openai_api_base=os.getenv("CEREBAS_BASE_URL"),
    reasoning_effort="medium"
)

class Agent:

    def __init__(self, id: int, max_steps: Optional[int] = 20):
        self.id = id
        self.max_steps = max_steps

    def chat(self, message) -> Any:
        agent = create_agent(
            model=llm,
            tools=[web_search, web_fetch],
            system_prompt=SYSTEM_PROMPT,

            
        )
        # result = agent.invoke({"messages": [message]})
        for chunk in agent.stream({"messages": [message]},stream_mode="updates"):
            yield chunk


