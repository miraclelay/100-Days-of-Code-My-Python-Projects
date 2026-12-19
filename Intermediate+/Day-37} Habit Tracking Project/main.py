import requests
from datetime import date
USERNAME = "miraclelay"
TOKEN = "TOKEN"
URL ="https://pixe.la/v1/users"

user_params = {
    "token" : TOKEN,
    "username" :USERNAME,
    "agreeTermsOfService" : "yes",
    "notMinor" : "yes"

}
response = requests.post(URL, json=user_params)


pixela_endpoint = "https://pixe.la/v1/users"

graph_params = {
    "id" : "test-graph",
    "name" : "graph-name",
    "unit":"commit",
    "type" : "int",
    "color": "ajisai"
    }

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

headers = {
    "X-USER-TOKEN": TOKEN,
}

response = requests.post(graph_endpoint, json=graph_params,headers=headers)
print(response.text)

pixel_creation_endpoint = f"{graph_endpoint}/{graph_params["id"]}"

pixel_parameters = {
    "date" : date.today().strftime("%Y%m%d"),
    "quantity" : input("How many problems did you solve today?"),
}

response = requests.post(pixel_creation_endpoint, json=pixel_parameters, headers=headers)
print(response.status_code)


response = requests.put(f"{pixel_creation_endpoint}/20261218", json={"quantity": "20"}, headers=headers)
print(response.status_code)

response = requests.delete(f"{pixel_creation_endpoint}/20261218", headers=headers)
print(response.status_code)