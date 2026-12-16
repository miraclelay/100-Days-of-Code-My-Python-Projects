import os
from twilio.rest import Client
import json

# Find your Account SID at twilio.com/console
# Provision API Keys at twilio.com/console/runtime/api-keys
# and set the environment variables. See http://twil.io/secure
# For local testing, you can use your Account SID and Auth token
api_key = os.environ["TWILIO_API_KEY"]
api_secret = os.environ["TWILIO_API_SECRET"]
account_sid = os.environ["TWILIO_ACCOUNT_SID"]
client = Client(api_key, api_secret, account_sid)

message = client.messages.create(
    from_="whatsapp:+17372508034",
    to="whatsapp:+************",
    body = "qwerty",
    content_sid= "HXac51c61af94371da7904a767b414c2fc"
)

print(message.body)