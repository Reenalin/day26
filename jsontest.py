import json

data = {
    "name": "Reena",
    "age": 21,
    "skills": ["Python", "JavaScript"],
    "is_student": True
}

json_string = json.dumps(data)
print("JSON String from Python object:")
print(json_string)
print(type(json_string))
 
python_data = json.loads(json_string)
print("\nPython object from JSON string:")
print(python_data)   
print(type(python_data))

with open("data.json", "w") as file:
    json.dump(data, file)

with open("data.json", "r") as file:
    file_data = json.load(file)

print("\nData read from JSON file:")
print(file_data)
print(type(file_data))