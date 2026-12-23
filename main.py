# import req modules
import json

#create data
test_cases = {
    "id":"TC_001",
    "title":"verify login success",
    "preconditions":"chrome browser",
    "steps":"open-click-insert-check",
    "expected":"login success"
}

#Store the data in json file
with open("test.json","w")as f:
    json,json.dump(test_cases, f, indent="")
print("Data saveed!")




#load the data from file
with open("test.json","r")as f:
    loaded_data = json.load(f)
    
    #diaplat all the data
print("ID :  ",loaded_data["id"])
print("Title :  ",loaded_data["title"])