# Write test results

with open('test_results.txt','w') as file:
    file.write("TC01 - Pass\n")
    file.write("TC02 - Fail\n")
    file.write("TC03 - Pass\n")
    file.write("TC04 - Skipped\n")
    file.write("TC05 - Pass\n")

# Read and analyse test results

result_count = {"Pass": 0, "Fail": 0, "Skipped": 0}

with open("test_results.txt", "r") as file:
    content = file.read()
    new_list = content.splitlines()
    for line in new_list:
        test_id, status = line.split(" - ")
        result_count[status] += 1
        # Increment the corresponding dictionary counter

# Print total, passed, failed and skipped counts
print("Total:",len(result_count))
for i in result_count:
    print(i , ':' ,result_count[i])

#     Append a result
with open('test_results.txt','a') as file:
    file.write("TC06 - Fail")


# Handle missing files
try:
    with open('missing.txt','r') as file:
        print(file.read())
except FileNotFoundError as e:
    print('Test data file not found')
