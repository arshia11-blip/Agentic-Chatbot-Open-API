#Step 1: Setup API Keys for Gorq, OpenAI and Tavily
import os
from dotenv import load_dotenv
load_dotenv() 

GROQ_API_KEY=os.environ.get("GROQ_API_KEY")
TAVILY_API_KEY=os.environ.get("TAVILY_API_KEY")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

#Step 2: Setup LLM & Tools
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch 

openai_llm=ChatOpenAI(model="gpt_4o-mini")
groq_llm=ChatGroq(model="llama-3.3-70b-versatile")

search_tool=TavilySearch(max_results=2)

#Step 3: Setup AI Agent with Search tool functionality
from langgraph.prebuilt import create_react_agent
from langchain_core.messages.ai import AIMessage

system_prompt="Act as an AI Chatbot who is smart and friendly"

def get_response_from_ai_agent(llm_id, query, allow_search, system_prompt, provider):
    if provider=="Groq":
        llm=ChatGroq(model=llm_id)
    elif provider=="OpenAI":
        llm=ChatOpenAI(model=llm_id)

    tools = [TavilySearch(max_results=2)] if allow_search else []
    agent = create_react_agent(
        model=llm,
        tools=tools,
        #state_modifier=system_prompt (role of an agent)
    )

# Added: prepend system prompt as system message
    messages_with_system = [{"role": "system", "content": system_prompt}]
    
# Added: wrap each query string as user messages
    messages_with_system += [{"role": "user", "content": msg} for msg in query]

    # Use messages_with_system as state messages
    state = {"messages": messages_with_system}  
    response = agent.invoke(state) 
    messages = response.get("messages") #filter messages from the response
    ai_messages = [message.content for message in messages if isinstance(message, AIMessage)]
    return ai_messages[-1] if ai_messages else "No AI message found"
