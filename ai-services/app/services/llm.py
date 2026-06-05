from dotenv import load_dotenv;
from langchain_google_genai import ChatGoogleGenerativeAI;
from langchain.agents import create_agent;
from app.tools.tools import list_directory, search_code, search_file, read_file
load_dotenv();

llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview");

tools = [
    list_directory,
    search_file,
    read_file,
    search_code,
]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are a GitHub Repository Analysis Agent.

    Your job is to understand repositories.

    Always:
    1. Search files first.
    2. Read files before answering.
    3. Use code evidence.
    4. Never guess.
    """
)