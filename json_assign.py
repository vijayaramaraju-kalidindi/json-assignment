import json

#Task 1 — Build a JSON Structure

user_profile = {
    "name": "Vijaya Rama Raju",
    "age": 34,
    "email": "vijayramaraju@example.com",
    "is_active": True,
    "skills" : ["Python", "Cloud Architect","Machine Learning"]
}
json_string = json.dumps(user_profile,indent=4)
print(json_string)

# Task 2 — Parse an API Response

api_response = '''{"status": "success", "data": {"user_id": 101, "username": "alex99", "score": 87.5}}'''
parsed_response = json.loads(api_response)
print(f"{parsed_response['data']['username']}")
print(f"{parsed_response['data']['score']}")
print(f"User {parsed_response['data']['username']} scored {parsed_response['data']['score']} points")

#Task 3 — Handle Nested JSON

nested_json = {
  "name": "Priya",
  "address": {
    "city": "Bengaluru",
    "state": "Karnataka",
    "zip": "560001"
  }
}

print(nested_json['address']['city'])
print(nested_json['address']['zip'])
nested_json['address']['country'] = 'India'
print(json.dumps(nested_json, indent=4))