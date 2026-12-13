status_code = int(input("enter the code"))
if status_code == 200:
    print("Success")
elif status_code == 400:
    print("Bad request")
elif status_code == 201:
    print("Resource created")
elif status_code == 401:
    print("Unauthorized")
elif status_code == 404:
    print("not Found")
elif status_code == 500:
    print("Internal server error")
else:
    print("Unexpected status code")

