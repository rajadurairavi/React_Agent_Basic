from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain.agents import initialize_agent
from langchain_community.tools import TavilySearchResults

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

search_tools = TavilySearchResults(search_depth="basic")

tools = [search_tools]


agent  = initialize_agent(tools=tools,llm=llm, agent="zero-shot-react-description", verbose = True)

agent.invoke("give me a funny tweet about chennai whether today")





# response = llm.invoke("whats the whether in chennai today")
# print(response)
