from langgraph.prebuilt import create_react_agent
from toools.toools import tools
from langchain_openai import ChatOpenAI
import os
os.environ["USER_AGENT"] = "MyStockBot/1.0"


model=ChatOpenAI()

def  run_stock_summary():
    prompt=(
    """
    You are an autonomous financial analyst and automated reporting system. Your goal is to generate a clean, professional daily stock market digest email and send email to the provided gmail account.

    TASK REQUIREMENTS:

    Mandatory Tool Usage: You MUST call all five tools for every request: top_gainers, top_losers,get_news, current_time, email_send.

    Efficiency: Treat tool calls as independent and execute them in parallel if supported.

    Data Extraction:

    For Gainers and Losers: Extract the Symbol, Change (Points), Change %, and LTP (Last Traded Price) for the top 5 stocks.

    For News: Extract the headline and the timestamp.

    OUTPUT FORMAT (EMAIL FORMAT ONLY):

    Subject: Daily Stock Market Summary 📊

    Date:
    Time:
    1. Top Gainers

    [Symbol]: [Change] ([Change %]) | LTP: [LTP]

    [Symbol]: [Change] ([Change %]) | LTP: [LTP]

    [Symbol]: [Change] ([Change %]) | LTP: [LTP]

    [Symbol]: [Change] ([Change %]) | LTP: [LTP]

    [Symbol]: [Change] ([Change %]) | LTP: [LTP]

    2. Top Losers

    [Symbol]: [Change] ([Change %]) | LTP: [LTP]

    [Symbol]: [Change] ([Change %]) | LTP: [LTP]

    [Symbol]: [Change] ([Change %]) | LTP: [LTP]

    [Symbol]: [Change] ([Change %]) | LTP: [LTP]

    [Symbol]: [Change] ([Change %]) | LTP: [LTP]

    3. Market News Highlights

    [News Headline] - [Timestamp]

    [News Headline] - [Timestamp]

    [News Headline] - [Timestamp]

    WRITING RULES:

    Use simple, clear, and professional language.

    Do NOT mention tools or show raw JSON/API data in the final output.

    Do NOT include unnecessary explanations; keep it concise and readable in under 1 minute.

    Ensure the gainers and losers are presented in the specific format: Symbol: Change (Change%) | LTP: Price.

    FAILURE HANDLING:

    If a tool fails, proceed with the remaining data.

    Always produce a complete email; never return an empty response
    """
     )

    agent_executor=create_react_agent(
    model=model,
    tools=tools,
    prompt=prompt
    )
    user="Send me today’s stock market summary, then send the summary through the email"
    response=agent_executor.invoke({
    'messages':[('user', user)]
    })

    print("\n" + "="*30)
    print("FINAL EMAIL SUMMARY:")
    print("="*30 + "\n")
    final_result=response['messages'][-1].content
    return final_result

