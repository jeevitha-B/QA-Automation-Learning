import json

# Write browser configuration
config = {
    "browser": "Chrome",
    "environment": "QA",
    "timeout": 10,
    "headless": False
}

with open("config.json","w") as file:
    json.dump(config,file,indent=4)
# Read browser configuration
with open("config.json","r") as file:
    print(json.load(file))

# Data-driven test execution
test_data = [
    {"test_id": "TC01", "actual": 200, "expected": 200},
    {"test_id": "TC02", "actual": 404, "expected": 200},
    {"test_id": "TC03", "actual": 201, "expected": 201},
    {"test_id": "TC04", "actual": 500, "expected": 200}
]
with open("test_data.json","w") as file:
    json.dump(test_data,file,indent=4)

with open("test_data.json","r") as file:
    contents = json.load(file)
    total,passed,failed = 0,0,0
    for i in contents:
        total+=1
        if i['actual'] == i['expected']:
            print(i['test_id'], ':', "Pass")
            passed+=1
        else:
            print(i['test_id'], ':', 'Fail')
            failed+=1
    print("Total:",total)
    print("Pass:",passed,"Fail:",failed)

#Handle invalid JSON
data = '{"status": 200, "active": True}'
with open("data.json","w") as file:
    json.dump(data,file,indent=4)
with open("data.json","r") as file:
    try:
        contents = json.loads(file)
        print(contents)
    except json.decoder.JSONDecodeError:
        print("Invalid JSON data")
