from langchain_community.tools import tool
from rag.stock_losers_gainers import top_5_gainers
from rag.stock_losers_gainers import top_5_losers
from rag.stock_rag_news import get_latest_nepal_news
from rag.stock_losers_gainers import get_time
from rag.stock_email_sender import email_sender

@tool
def top_gainers():
    "to fetch the 5 top gainers from the API"

    return top_5_gainers()

@tool
def top_losers():
    "to fetch the 5 top losers from the API"

    return top_5_losers()

@tool
def get_news():
    "to fetch the 3 headline from the Online Khabar"

    return get_latest_nepal_news()

@tool
def current_time():
    "to get the current date and time"

    return get_time()

@tool
def email_send(final_result:str)->str:
    "to send the email to the users"
    return email_sender(final_result)


tools=[get_news, top_gainers, top_losers, current_time, email_send]




