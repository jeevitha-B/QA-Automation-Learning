from os import environ


def find_largest(*args):
    largest = list(args)[0]
    for i in list(args):
        if i > largest:
            largest = i
    return largest
print(find_largest(-1,-2,-3,-4,-5))
print(find_largest(1,2,3,4,5))

# Test execution summary
# Create a function that accepts any number of test results
def test_summary(*args):
    result_dict = {'Passed':0, 'Failed':0, 'Skipped':0, 'Total':0}
    for arg in args:
        arg = arg.lower()
        if arg == 'pass':
            result_dict['Passed'] += 1
        elif arg == 'fail':
            result_dict['Failed'] += 1
        elif arg == 'skipped':
            result_dict['Skipped'] += 1
    result_dict['Total'] = len(args)
    return result_dict
print(test_summary("Pass", "Fail", "pass", "Skipped", "Pass"))


# API status validation
# Create a reusable function:

def validate_response(actual_status, expected_status=200):
    return actual_status == expected_status
print(validate_response(200))
print(validate_response(400))
print(validate_response(201,201))
print(validate_response(500, 200))

#browser configuration
def configure_browser(**kwargs):
    browser = kwargs.get("browser", "Chrome")
    timeout = kwargs.get("timeout", 10)
    headless = kwargs.get("headless", False)
    environment = kwargs.get("environment", "QA")
    return {'browser': browser, 'timeout': timeout, 'headless': headless, 'environment': environment}

print(configure_browser(browser="Firefox", headless=True))