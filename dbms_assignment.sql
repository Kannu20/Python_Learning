Q1. DDL stands for: (a) Data Display Language (b) Data Definition Language (c) Data Deletion Language (d) Data Design Logic 

ans. b

Q2. Which of these is NOT a DDL command? (a) CREATE (b) ALTER (c) INSERT (d) DROP 

ans. c

Q3. Create the students table: student_id (INT, primary key), name (VARCHAR 50), age (INT), city (VARCHAR 30). Hint: Use CREATE TABLE with PRIMARY KEY on student_id.

ans. create table students(student_id int primary key, name varchar(50), age int, city varchar(30));

Q4. Create the courses table: course_id (INT, primary key), course_name (VARCHAR 50, NOT NULL), fee (DECIMAL 8,2). Hint: Use NOT NULL for course_name and DECIMAL(8,2) for fee.

ans. create table courses(course_id int primary key, course_name varchar(50) not null, fee decimal(8,2));

Q5. Create the enrollments table: enroll_id (primary key), student_id, course_id. Make student_id and course_id foreign keys. Hint: Use two FOREIGN KEY ... REFERENCES ... constraints. 

ans. create table enrollments(enroll_id int primary key, student_id int, foreign key(student_id) references students(student_id), course_id int, foreign key(course_id) references courses(course_id));


Q6. Add a new column email (VARCHAR 100) to the students table. Hint: Use ALTER TABLE with ADD. 

ans. alter table students add email varchar(100);


Q7. Change the datatype of name in students to VARCHAR(100). Hint: Use ALTER TABLE with MODIFY. 

ans. alter table students modify name varchar(100);


Q8. Drop the city column from students. Hint: Use ALTER TABLE with DROP COLUMN.

ans. alter table students drop city;

Q9. Rename the table students to learners. Hint: Use the RENAME TABLE ... TO ... command. 

ans. rename table students to learners;


Q10. Rename the column age to student_age in the learners table. Hint: Use ALTER TABLE with RENAME COLUMN ... TO ...

ans. alter table learners rename column age to student_age;


Q11. Write the general syntax of the TRUNCATE command. Hint: Start with the word TRUNCATE. 

ans. truncate table tablename;


Q12. Remove all rows from enrollments using TRUNCATE. After running it, does the table structure still exist? Hint: Write the TRUNCATE query, then think: is the structure or only the data removed? 

ans. truncate table enrollments;

after running this command all the rows will delete and structure remains exist.


Q13. What is the difference between DROP TABLE and TRUNCATE TABLE? Hint: One removes data and structure, the other removes only data. 

ans. difference b/w drop table and truncate table is that drop table remove whole data with structure and truncate table remove the date and structure remains


Part 3: Section B - DML (Q14 to Q23)

Q14. Which of these are DML commands? (a) INSERT, UPDATE, DELETE (b) CREATE, ALTER, DROP (c) TRUNCATE, RENAME (d) None

ans. a


Q15. Insert into courses using column names: 101, 'SQL Basics', 4500. Hint: Use INSERT INTO with column names, then VALUES.

ans. insert into courses(course_id, course_name, fee) values(101, 'SQL Basics', 4500);

Q16. Insert 3 rows in one query using column names: (102, 'Python', 6000), (103, 'Java', 7000), (104, 'Web Design', 5500). Hint: Use one INSERT with one VALUES; separate the rows with commas.

ans. insert into courses(course_id, course_name, fee) values(102, 'Python', 6000),(103, 'Java', 7000), (104, 'Web Design', 5500);

Q17. Insert into students using direct values (no column names): (1, 'Aman', 20, 'Jaipur'). Hint: Use INSERT INTO table VALUES (...); keep the same column order as the table.

ans. insert into students values(1, 'Aman', 20, 'Jaipur')


Q18. Insert into enrollments: enroll_id 1, student_id 1, course_id 101 (direct values). Hint: Direct values, no column names. 

ans. insert into enrollments values(1, 1, 101)

Q19. What happens if you insert into enrollments a student_id that does not exist in students? Why? Hint: Think about the foreign key rule.

ans. If we insert a student_id that does not exist in the students table, MySQL will generate a foreign key constraint error because the foreign key value must exist in the referenced parent table.

Q20. Update the fee of the course with course_id = 102 to 6500. Hint: Use UPDATE, SET and WHERE.

ans. update courses set fee = 6500 where course_id = 102;

Q21. Update city to 'Delhi' and age to 21 for the student with student_id = 1. Hint: Update two columns in one query; separate them with a comma. 

ans. update students set city = 'Delhi' , age = 21 where student_id = 1;

Q22. What happens if you run UPDATE courses SET fee = 5000; without a WHERE clause? Hint: Which rows change when there is no condition?

ans. if we don't use where then it will change all the rows.

Q23. Delete the student whose student_id is 1. What happens if you run DELETE FROM students; without WHERE? Hint: Use DELETE FROM with WHERE. Then think about what happens without WHERE.

ans. delete from students where student_id = 1;

here if we directly delete student_id from student then it will foreign key constraint error, so we have to require to delete child record first

delete from enrollements where student_id = 1;

delete from students where student_id = 1;

delete from students;

if we don't use where then it will delete all the rows of student


Part 4: Section C - Primary Key and Foreign Key (Q24 to Q25) 

Q24. True or False (give reasons): (a) A primary key can contain NULL values. (b) A primary key can have duplicate values. (c) A table can have a composite primary key (more than one column). Hint: Primary key = unique + not null.

ans. a - No, primary key doesn't contain null value because it is always unique
     b - No, primary key can't duplicate values because it is always unique
     c - Yes, A table can have a composite primary key (more than one column)

Q25. What is a foreign key? Why can't you DROP the students table first when enrollments refers to it? Hint: Think of parent table and child table. Which one is dropped first?

ans. foregin key is used to establish relationship between two table like we have done with students and enrollments,
     we can't drop student table first because it will give frogein key constraints error because we have to first delete child table
     of column table that we make foregin key after that we can delete parent table

