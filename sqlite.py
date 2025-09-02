
import sqlite3

#connect to the SQLite database
connection = sqlite3.connect('student.db')
## create a cursor object to insert record , create table , retrieve records etc
cursor = connection.cursor()

## create the table info 

table_info ="""
create table STUDENT(NAME VARCHAR(25), CLASS VARCHAR(25), SECTION VARCHAR(25),MARKS INT);

"""

cursor.execute(table_info)

## Insert some records into the table

cursor.execute('''insert into STUDENT values('John','10th','A',85)''')
cursor.execute('''insert into STUDENT values('Alice','10th','B',90)''') 
cursor.execute('''insert into STUDENT values('Bob','9th','A',78)''')
cursor.execute('''insert into STUDENT values('Eve','9th','B',88)''')
cursor.execute('''insert into STUDENT values('Charlie','10th','A',92)''')
cursor.execute('''insert into STUDENT values('David','9th','B',80)''')


## Display the records

print("The inserted records are : ")

data = cursor.execute('''select * from STUDENT''')

for row in data:
    print(row)

#close the connection

connection.commit()
connection.close()    