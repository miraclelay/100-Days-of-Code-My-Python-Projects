import requests
import twilio.rest
import requests_cache
import datetime
from twilio.rest import Client
import json


STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"


## STEP 1: Use https://newsapi.org/docs/endpoints/everything
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").
#HINT 1: Get the closing price for yesterday and the day before yesterday. Find the positive difference between the two prices. e.g. 40 - 20 = -20, but the positive difference is 20.
#HINT 2: Work out the value of 5% of yesterday's closing stock price.


parameters = {
    "function" : "TIME_SERIES_DAILY",
    "symbol" : STOCK,
    "outputsize": "compact",
    "apikey" :"API_KEY"
}
response = requests.get(STOCK_ENDPOINT, params=parameters)
data = response.json()
#today
date = datetime.datetime.today()
today = date.strftime("%Y-%m-%d")
# One day before
date_yesterday = date - datetime.timedelta(days=1)
yesterday = date_yesterday.strftime("%Y-%m-%d")
# Two days before
date_yesterday_2=date - datetime.timedelta(days=2)
yesterday2=date_yesterday_2.strftime("%Y-%m-%d")



day_befores_stock = data["Time Series (Daily)"][yesterday]["1. open"]
two_days_befores_stock = data["Time Series (Daily)"][yesterday2]["1. open"]


percentage = (float(day_befores_stock) - float(two_days_befores_stock))/float(day_befores_stock)*100

if -5 <= percentage < 5:

## STEP 2: Use https://newsapi.org/docs/endpoints/everything
# Instead of printing ("Get News"), actually fetch the first 3 articles for the COMPANY_NAME.
#HINT 1: Think about using the Python Slice Operator

    parameters = {
         "apiKey":"NEWS_API_KEY",
         "q": STOCK
    }

    response = requests.get(NEWS_ENDPOINT, params=parameters)
    data = response.json()
    data["articles"]



    news=data["articles"][slice(3)]

    ## STEP 3: Use twilio.com/docs/sms/quickstart/python
    # Send a separate message with each article's title and description to your phone number.
    #HINT 1: Consider using a List Comprehension.
    new_dict = {news[i]["title"]: news[i]["description"] for i in range(3) }
    for news in new_dict:
        BOT_TOKEN = "TELEGRAM_BOT_TOKEN"
        CHAT_ID = "TELEGRAM_CHAT_ID"

        base = "https://" + "api." + "telegram.org"
        endpoint = "/b" + "ot" + BOT_TOKEN + "/sendMessage"
        tel_url = base + endpoint

        twilio_account_sid = "ACOUNT_SID"
        twilio_auth_token = "AUTH_TOKEN"
        client = Client(twilio_account_sid, twilio_auth_token)

    #Twilio doesn't support free customize messages for Turkey
        # message = client.messages.create(
        #     from_= "whatsapp:+17372508034",
        #     to= "whatsapp:+90*********",
        #     content_sid="HXfe5ab5f00277942d4d4200328b4d403c",
        #     content_variables=json.dumps({
        #         "1": "TSLA: 🔺5%",
        #         "2": news_title
        #     })
        # )

        if percentage<0:

            payload = {
            "chat_id": CHAT_ID,
            "text": f"TSLA: 🔻{round(percentage)}%\nHeadline: {news[news]["title"]}\nBrief: {news[news]["description"]}"
            }
        else:
            payload = {
                "chat_id": CHAT_ID,
                "text": f"TSLA: 🔺{round(percentage)}%\nHeadline: {news[news]["title"]}\nBrief: {news[news]["description"]}"
            }

        response = requests.post(tel_url, data=payload)
    print(response.json())
