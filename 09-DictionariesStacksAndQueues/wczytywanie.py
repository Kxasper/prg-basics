import json

with open("09-DictionariesStacksAndQueues/dogs.json", "r") as f:
    reader=json.load(f)
    for item in reader:
        if item['vaccinated']:
            print(item['name'], item['age'],"-",item['vaccinated'])