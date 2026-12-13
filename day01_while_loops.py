#Print numbers from 1 to 10 using a while loop.
num = 1
while num < 11:
    print(num)
    num += 1
#Print numbers from 10 to 1 using a while loop
num =10
while 1<= num <= 10:
    print(num)
    num -=1
#Print numbers from 1 to 10 using a loop, but skip the number 5 using continue.
num = 1
while num < 11:
    if num == 5:
        num+=1
        continue
    print(num)
    num += 1
#Find the first failed test case using break
test = 0
test_results = ["Pass", "Pass", "Fail", "Pass", "Fail"]
while test < len(test_results):
    if test_results[test].lower() == "fail":
        print("first failed test case:", test+1)
        break
    test+=1
