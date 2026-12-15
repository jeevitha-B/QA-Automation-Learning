#Find the highest-paid employ
employees = {
    "Arun": 45000,
    "Priya": 65000,
    "Kumar": 55000,
    "Divya": 75000
}
all_items = list(employees.items())
print(all_items)
high_paid_employee, highest_salary = all_items[0]
for employee in all_items[1:]:
    if employee[1] > highest_salary:
        high_paid_employee, highest_salary = employee
print("Employee:",high_paid_employee)
print("Salary:",highest_salary)

#Merge two dictionaries
a = {"Python": 10, "Selenium": 20}
b = {"Selenium": 15, "Pytest": 30}
c=a.copy()
c.update(b)
for i in c:
    if i in a and i in b:
        c[i]=a[i]+b[i]

print(c)

#Word frequency
text = "Python Selenium Python Pytest Selenium Python"
words_count = {}
for word in text.split():
    if word not in words_count:
        words_count[word] = 1
    else:
        words_count[word] += 1
print(words_count)

#vaalidate
response = {
    "status": 200,
    "data": {
        "role": "SDET",
        "active": True
    }
}

status = response.get("status", False)
role = response.get("data", {}).get("role", "QA")
active = response.get("data", {}).get("active", False)
if status==200 and role=="SDET" and active:
    print("PASS")
else:
    print("FAIL")
