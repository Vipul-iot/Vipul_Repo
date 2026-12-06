import json


print("this is feature branch 1 start.....")

with open('mydata.json', 'r') as file:
    data = json.load(file)

print(data)    
print(type(data))


for key, value in data.items():
    print(f"{key}: {value}")
    print(data[key][0]['name'])


print("this is feature branch 1 end.....")

