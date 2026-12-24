#1
status_codes = [200, 201, 404, 500, 204, 400, 503]
expected_output = [response for response in status_codes if 200 <= response <=299]
print(expected_output)

#2 Extract failed test case IDs
test_results = [
    {"test_id": "TC01", "status": "Pass"},
    {"test_id": "TC02", "status": "Fail"},
    {"test_id": "TC03", "status": "Pass"},
    {"test_id": "TC04", "status": "Fail"}
]

expected_output = [test['test_id'] for test in test_results if test['status'] == "Fail"]
print(expected_output)

#3 Filter dictionary
response_times = {
    "Login": 1.2,
    "Search": 3.5,
    "Checkout": 4.2,
    "Logout": 0.8
}

expected_output ={key:value for key,value in response_times.items() if value > 3}
print(expected_output)

#1
response_times = [1.2, 2.5, 0.8, 3.4]
expected_output = list(map(lambda x:x*1000, response_times))
print(expected_output)
#2-filter()
test_results = [
    {"test_id": "TC01", "status": "Pass"},
    {"test_id": "TC02", "status": "Fail"},
    {"test_id": "TC03", "status": "Pass"},
    {"test_id": "TC04", "status": "Fail"}
]
expected_output = list(filter(lambda test:test["status"]=="Fail",test_results))
print(expected_output)

#3 - reduce()
from functools import reduce
execution_times = [10, 20, 15, 30, 25]
expected_output = reduce(lambda x,y:x+y,execution_times)
print(expected_output)

#4 -sorted()
apis = [
    {"name": "Login", "time": 1.2},
    {"name": "Search", "time": 3.5},
    {"name": "Checkout", "time": 4.2},
    {"name": "Logout", "time": 0.8}
]
expected_output = sorted(apis, key=lambda api:api["time"])
print(expected_output)

#Generate test case IDs
def generate_test_ids(num_tests):
    return (f"TC{i+1}" for i in range(num_tests))

test_ids = generate_test_ids(5)
for i in test_ids:
    print(i)

#Generate only failed test cases
test_results = [
    {"test_id": "TC01", "status": "Pass"},
    {"test_id": "TC02", "status": "Fail"},
    {"test_id": "TC03", "status": "Pass"},
    {"test_id": "TC04", "status": "Fail"}
]
def generate_test_results(test_results):
    for test in test_results:
        if test["status"] == "Fail":
            yield test["test_id"]
gen = generate_test_results(test_results)
print(next(gen))
print(next(gen))
