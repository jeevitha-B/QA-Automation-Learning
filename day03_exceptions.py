#Safe division
def safe_divide(a, b):
    try:
        print(a/b)
    except (ZeroDivisionError,TypeError) as e:
        print("Exception:", e)
    finally:
        print("Completed")

safe_divide(10, 2)
safe_divide(10, 0)
safe_divide(10, '2')

#Safe list access
numbers = [10, 20, 30, 40]
try:
    index_number = int(input("Please enter a number: "))
    print(numbers[index_number])
except (ValueError, IndexError) as e:
    print("Exception:", e)


#API response validation
def validate_response(response):
    try:
        print(response['data']["role"])
    except KeyError as e:
        print("Exception:", e)
    finally:
        print("Validation completed")
validate_response({"status": 200,"data": {"user_id": 101,"role": "SDET"}})
validate_response({"status": 200,"data": {"user_id": 101}})

