# import json

# data = {"name": "Reena", "age": 21, "skills": ["Python", "SQL"]}

# json_string = json.dumps(data)
# print(json_string)

# datastring = json.loads(data)
# print(datastring["skills"])  # Access like Python dictionary


import json

data = {"name": "Reena", "age": 21, "skills": ["Python", "SQL"]}

# Convert Python dict to JSON string
json_string = json.dumps(data)
print(json_string)  # prints: {"name": "Reena", "age": 21, "skills": ["Python", "SQL"]}

# Convert JSON string back to Python dict
datastring = json.loads(json_string)
print(datastring["skills"])  # Access like Python dictionary