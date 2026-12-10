import csv
with open("emp.csv","w") as f:
    w = csv.writer(f)
    w.writerow(["eid","ename","eaddr","eage"])
    n = int(input("Enter no. of employee: "))
    for i in range(n):
        eid = int(input("Enter emp id = "))
        ename = input("Enter emp name = ")
        eaddr = input("Enter address = ")
        eage = int(input("Enter age = "))
        w.writerow([eid, ename, eaddr, eage])
print("Emp data written successfully.....")