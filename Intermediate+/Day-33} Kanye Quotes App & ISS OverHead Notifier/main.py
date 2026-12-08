import requests
import datetime as dt
# response = requests.get(url="http://api.open-notify.org/iss-now.json")
# response.raise_for_status()
# data = response.json()
# print(data)
# # if response.status_code == 404:
# #     raise Exception("That resource does not exist.")
# # elif response.status_code == 401:
# #     raise Exception("You are not authorized to access this resource.")
#
# longitude = data['iss_position']["longitude"]
# print(longitude)

MY_LAT = 51.234
MY_LONG = 5.234

parameters = {
    "lat": MY_LAT,
    "lon": MY_LONG,
}


response = requests.get(url="https://api.sunrise-sunset.org/v2", params=parameters)
data = response.json()
print(data)

sunrise = data["sunrise"].split("T")[1].split(":")[0]
sunset = data["sunset"].split("T")[1].split(":")[0]
print(sunrise)
print(sunset)

time_now =dt.now()
print(time_now)