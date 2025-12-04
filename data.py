import requests

api_parameters = {
    "amount" : 10,
    "type": "boolean",
    "category" : 18
}
response =  requests.get("https://opentdb.com/api.php" , params=api_parameters) #these are enter after ? in the url
data = response.json()
question_data  = data["results"]
