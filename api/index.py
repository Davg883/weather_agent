# file: api/index.py

from fastapi import FastAPI
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate

# Import the "superpower" you just created
from tools import get_current_weather

# 1. Initialize the web application
app = FastAPI()

# 2. Set up your Agent (The "Head Chef")
llm = ChatOpenAI(model="gpt-4o")
tools = [get_current_weather]
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])
agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# 3. Define the input format for your API
class UserRequest(BaseModel):
    message: str

# 4. Create the API endpoint that the outside world will call
@app.post("/api/invoke")
async def invoke_agent(request: UserRequest):
    """
    This endpoint is the public "front door" to your agent.
    """
    response = await agent_executor.ainvoke({"input": request.message})
    return {"response": response['output']}