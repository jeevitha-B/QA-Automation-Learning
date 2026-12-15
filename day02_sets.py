#Find common elements
a = [10, 20, 30, 40, 50,30]
b = [30, 40, 50, 60, 70]
c=set()
for i in a:
    if i in b:
        c.add(i)
print(c)

# Find unique elements across both lists
d=a+b
e=set()
for i in d:
    if not (i in a and i in b):
        e.add(i)
print(e)

#QA automation scenario
expected_tests = {"TC01", "TC02", "TC03", "TC04", "TC05"}
executed_tests = {"TC01", "TC03", "TC05"}

total_testcases = len(expected_tests.union(executed_tests))
pending_testcases = expected_tests.difference(executed_tests)
print("Total test cases:",total_testcases)
total_executed_tests = len(executed_tests)
print("Executed test cases:", total_executed_tests)
print("Pending test cases:", len(pending_testcases))
print("Execution percentage:",(total_executed_tests/total_testcases)*100)


