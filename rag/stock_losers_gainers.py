import requests
import json
# import time

def url_parser(url):
    return requests.get(url).json()

def get_time():
    import datetime
    now = datetime.datetime.now() # Current local date and time
    return now.strftime("%Y-%m-%d %H:%M:%S")



def top_5_gainers():
    gainer = url_parser("http://localhost:3002/nepse/top-gainer")

    data = gainer['data']['data']

    # sort by diff percentage
    sorted_data = sorted(
        data,
        key=lambda x: float(x["diff_per"]),
        reverse=True
    )

    # take top 5
    top_5 = sorted_data[:5]

    return json.dumps(top_5)


def top_5_losers():
    losers = url_parser("http://localhost:3002/nepse/top-loser")

    data = losers['data']['data']

    # sort by diff percentage (lowest first)
    sorted_data = sorted(
        data,
        key=lambda x: float(x["diff_per"]),
        reverse=False
    )

    # take top 5 losers
    top_5 = sorted_data[:5]

    return json.dumps(top_5)



# response=top_5_losers()
# response1=top_5_gainers()
# print(response)
# print(response1)
        