#Find the second-largest number
numbers = [10, 45, 20, 65, 65, 30, 55]
largest = numbers[0]
second_largest = 0
for i in list(set(numbers[1:])):
    if i >largest:
        second_largest = largest
        largest = i
    elif i >second_largest:
        second_largest = i
print(second_largest)

#Find duplicate elements
numbers = [1, 2, 3, 2, 4, 5, 1, 3, 2]
new_list = []
for i in numbers:
    if i not in new_list and numbers.count(i)>1:
        new_list.append(i)
print(new_list)

#Remove duplicate elements
numbers = [10, 20, 10, 30, 20, 40]
new_list = []
for i in numbers:
    if i not in new_list :
        new_list.append(i)
print(new_list)

#Find the missing number
numbers = [1, 2, 3, 5, 6, 7]
missing_numbers = 0
for i in range(1,len(numbers)):
    if i not in numbers:
        missing_numbers = i
        break
print(missing_numbers)

#Compare the expected and actual product lists displayed on an e-commerce website.
expected_products = ["Laptop", "Mobile", "Tablet", "Camera"]
actual_products = ["Laptop", "Mobile", "Camera", "Headphones"]
sorted_expected_products = expected_products.sort()
actual_sorted_products = actual_products.sort()
missing_products = []
unexpected_products = []
matching_products = []
overall_list = list(set(expected_products+actual_products))

for i in overall_list:
    if i in expected_products and i in actual_products:
        matching_products.append(i)
    elif i in actual_products and i not in expected_products:
        unexpected_products.append(i)
    elif i in expected_products and i not in actual_products:
        missing_products.append(i)
Test_result = False
if sorted_expected_products is actual_sorted_products:
    print
print('Missing products:', missing_products)
print('Unexpected products:', unexpected_products)
print('Matching products:', matching_products)
print('Test Result:', )