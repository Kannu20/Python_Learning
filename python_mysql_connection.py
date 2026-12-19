import mysql.connector

try:
    connection = mysql.connector.connect(user = "root", password = "kannu@123", host = "localhost", port = 3306) # host and port are optional
    if connection.is_connected():
        print("Connected Successfully")
     
except mysql.connector.Error as error:
    print("Unable to connect", error)
    

# sql = "create database school"
# cur = connection.cursor() # it will create connection and excute the query

# cur.execute(sql)
# cur.close()
# connection.close()

connection = mysql.connector.connect(user = "root", password = "kannu@123", database = "school", host = "localhost", port = 3306) 

# create table structure
# sql = "create table student(student_roll_no int primary key, student_name varchar(30), student_address varchar(20))"

# cur = connection.cursor()

# cur.execute(sql)
# cur.close()
# connection.close()

# add columns
# sql = "alter table student add(student_age int , student_gender varchar(20))"

# insert data into table
# sql = "insert into student values(01, 'Kanishak', 'Jaipur', 21, 'Male'), (02, 'Nistha', 'Newai', 22, 'Female'), (03, 'Aman', 'Kota', 20, 'Male')"

# update data of table
# sql = "update student set student_name = 'Ankit', student_age = 21, student_address = 'Goa' where student_roll_no = 3"

# sql = "delete from student where student_roll_no = 3"

sql = "select * from student"
cur = connection.cursor() 

cur.execute(sql)

student_data = cur.fetchall()

# for i in student_data:
#     print(i)
print(student_data)
connection.commit() # Used to commit the data at sql server
cur.close()
connection.close()