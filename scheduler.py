import time
import schedule 

from main import run_stock_summary

def job():
    result = run_stock_summary()
    print(result)

schedule.every().day.at("16:42").do(job)

print("schedule started")

while True:
    print("checking schedule...")
    schedule.run_pending()
    time.sleep(1)