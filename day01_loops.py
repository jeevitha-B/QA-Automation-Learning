#Print numbers from 1 to 10 using a for loop
for i in range(1,11):
    print(i)
#Print all even numbers from 1 to 20 using a for loop and an if condition
for i in range(1,21):
    if i%2==0:
        print(i)
#Calculate the sum of numbers from 1 to 10 using a for loop, without using the built-in sum() function.
sum_of_numbers = 0
for i in range(1,11):
    sum_of_numbers+=i
print(sum_of_numbers)
#Count the number of passed and failed test cases in the following list
test_results = ["Pass", "Fail", "Pass", "Pass", "Fail", "Pass"]
pass_count,fail_count = 0,0
for result in test_results:
    if result == "Pass":
        pass_count+=1
    else:
        fail_count+=1

print("Pass:",pass_count)
print("Fail:",fail_count)
print("Total:",pass_count+fail_count)