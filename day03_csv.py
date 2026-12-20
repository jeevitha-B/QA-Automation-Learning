import csv

with open("test_results.csv", "w", newline="") as file:
    writer =csv.writer(file)
    writer.writerow(["test_id", "actual_status", "expected_status"])
    writer.writerows([
        ["TC01", 200, 200],
        ["TC02", 404, 200],
        ["TC03", 201, 201],
        ["TC04", 500, 200]
    ])
with open("test_results.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    file = open("sample.csv", "w", newline="")
    writer = csv.DictWriter(file,fieldnames=["test_id", "actual_status", "expected_status","result"])
    writer.writeheader()


    total, passed, failed = 0, 0, 0
    for row in reader:
        total += 1
        if row['actual_status'] == row['expected_status']:
            print(row['test_id'], ':', "Pass")
            writer.writerow({"test_id": row['test_id'], "actual_status": row['actual_status'], "expected_status": row[
                'expected_status'], "result": "Pass"})
            passed += 1
        else:
            print(row['test_id'], ':', 'Fail')
            writer.writerow({"test_id": row['test_id'], "actual_staus": row['actual_status'], "expected_status": row[
                'expected_status'], "result": "Fail"})
            failed += 1
    print("Total:", total)
    print("Pass:", passed, "Fail:", failed)
    file.close()