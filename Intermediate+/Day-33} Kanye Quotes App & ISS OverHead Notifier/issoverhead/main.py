import smtplib

import requests
from datetime import datetime

MY_LAT = 51.507351 # Your latitude
MY_LONG = -0.127758 # Your longitude

response = requests.get(url="http://api.open-notify.org/iss-now.json")
response.raise_for_status()
data_1 = response.json()
print(data_1)

iss_latitude = float(data_1["iss_position"]["latitude"])
iss_longitude = float(data_1["iss_position"]["longitude"])

#Your position is within +5 or -5 degrees of the ISS position.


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
print(sunset)
print(sunrise)
time_now = datetime.now()
time=time_now.hour
print(data_1["iss_position"]["latitude"])
#If the ISS is close to my current position
if int(MY_LAT) == data_1["iss_position"]["latitude"] and int(MY_LONG) == data_1["iss_position"]["longitude"]:

# and it is currently dark
    if sunset <= time or time <= sunrise:

# Then send me an email to tell me to look up.
        E_MAIL = "mirac.kavakli3@gmail.com"
        PASSWORD = "gpxj souz plwe yahl"
        MSG="Heyy, Look Up Angela. Tell me, is there any stars?"
        connection = smtplib.SMTP("smtp.gmail.com")
        connection.starttls()
        connection.login(user=E_MAIL, password=PASSWORD)
        connection.sendmail(from_addr=E_MAIL,to_addrs="miracinyenisi@gmail.com", msg=f"subject:Look Up Reminder\n\n {MSG}")

# BONUS: run the code every 60 seconds.



