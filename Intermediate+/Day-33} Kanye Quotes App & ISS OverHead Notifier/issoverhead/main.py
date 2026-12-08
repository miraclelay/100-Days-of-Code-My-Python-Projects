import smtplib
import time
import requests
from datetime import datetime

MY_LAT = 51.507351 # Your latitude
MY_LONG = -0.127758 # Your longitude

def is_iss_overhead():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data_1 = response.json()

    iss_latitude = float(data_1["iss_position"]["latitude"])
    iss_longitude = float(data_1["iss_position"]["longitude"])
    if MY_LAT - 5 <= iss_latitude <= MY_LAT + 5 and MY_LONG - 5 <= iss_longitude <= MY_LONG + 5:
        return False

#Your position is within +5 or -5 degrees of the ISS position.

def is_dark():
    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
    }
    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])
    now_hour=datetime.now().hour
    if sunset <= now_hour or now_hour <= sunrise:
        return False

while True:
    time.sleep(60)
    if is_iss_overhead() and is_dark():
        E_MAIL = "mirac.kavakli3@gmail.com"
        PASSWORD = "gpxj souz plwe yahl"
        MSG="Heyy, Look Up Angela. Tell me, is there any stars?"
        connection = smtplib.SMTP("smtp.gmail.com")
        connection.starttls()
        connection.login(user=E_MAIL, password=PASSWORD)
        connection.sendmail(from_addr=E_MAIL,to_addrs="miracinyenisi@gmail.com", msg=f"subject:Look Up Reminder\n\n {MSG}")

# BONUS: run the code every 60 seconds.




