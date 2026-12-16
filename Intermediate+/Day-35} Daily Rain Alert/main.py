import requests
from twilio.rest import Client
import os

api_key = os.environ["API_KEY"]
URL = os.environ["URL"]
account_sid=os.environ["AC_SID"]
auth_token = os.environ["AUTH_TOKEN"]

weather_params = {
    "lat":55.879742,
    "lon":49.050419,
    "appid": api_key,
    "cnt":12
}

response = requests.get(url=URL, params=weather_params)
data = response.json()
will_rain = False
forecasts = []
for i in range(12):
    forecast =  data["list"][i]['weather'][0]["id"]
    print(forecast)
    if forecast < 700:
        will_rain = True

if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        from_="whatsapp:+17372508034",
        to="whatsapp:+*********",
        content_sid="HXac51c61af94371da7904a767b414c2fc"
    )



