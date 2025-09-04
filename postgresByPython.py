import psycopg2

#establishing the connection
conn = psycopg2.connect(database="postgres",user='postgres',password='password', host='127.0.0.1', port= '5432')
#Creating a cursor object using the cursor() method
cursor = conn.cursor()

#Executing a postgresql function using the execute() method
cursor.execute("select version()")

# Fetch a single row using fetchone() method.
data = cursor.fetchone()
print("Connection established to: ",data)

#Closing the connection
conn.close()

# ============================================================

#CREATING DATABASE

import psycopg2

#establishing the connection
conn = psycopg2.connect(
    database="postgres", user='postgres', password='password', host='127.0.0.1', port= '5432'
)
conn.autocommit = True

#Creating a cursor object using the cursor() method
cursor = conn.cursor()

#Preparing query to create a database
sql = '''CREATE database mydb'''

#Creating a database
cursor.execute(sql)
print("Database created successfully........")

#Closing the connection
conn.close()

# =============================================================

#CREATING TABLE

import psycopg2

# Establishing the connection
conn = psycopg2.connect(
database="mydb", user='postgres', password='password', host='127.0.0.1', port='5432'
)
# Creating a cursor object using the cursor() method
cursor = conn.cursor()

# Creating table as per requirement
sql = '''CREATE TABLE EMPLOYEE(
    FIRST_NAME CHAR(20) NOT NULL,
    LAST_NAME CHAR(20),
    AGE INT,
    GENDER CHAR(1),
    INCOME FLOAT
)'''
cursor.execute(sql)
print("Table created successfully........")

# Closing the connection
conn.close()

# =======================================================================

#INSERT RECORDS

import psycopg2

# Establishing the connection
conn = psycopg2.connect(
database="mydb", user='postgres', password='password', host='127.0.0.1', port='5432'
)
# Setting auto commit false
conn.autocommit = False

# Creating a cursor object using the cursor() method
cursor = conn.cursor()

# Creating table as per requirement
sql = '''CREATE TABLE EMPLOYEE(
    FIRST_NAME CHAR(20) NOT NULL,
    LAST_NAME CHAR(20),
    AGE INT,
    SEX CHAR(1),
    INCOME FLOAT
)'''
cursor.execute(sql)
print("Table created successfully........")

# Preparing SQL queries to INSERT a record into the database.
cursor.execute('''INSERT INTO EMPLOYEE(FIRST_NAME, LAST_NAME, AGE, SEX, INCOME) VALUES ('Ramya', 'Rama priya', 27, 'F', 9000)''')
cursor.execute('''INSERT INTO EMPLOYEE(FIRST_NAME, LAST_NAME, AGE, SEX, INCOME) VALUES ('Vinay', 'Battacharya', 20, 'M', 6000)''')
cursor.execute('''INSERT INTO EMPLOYEE(FIRST_NAME, LAST_NAME, AGE, SEX, INCOME) VALUES ('Sharukh', 'Sheik', 25, 'M', 8300)''')
cursor.execute('''INSERT INTO EMPLOYEE(FIRST_NAME, LAST_NAME, AGE, SEX, INCOME) VALUES ('Sarmista', 'Sharma', 26, 'F', 10000)''')
cursor.execute('''INSERT INTO EMPLOYEE(FIRST_NAME, LAST_NAME, AGE, SEX, INCOME) VALUES ('Tripthi', 'Mishra', 24, 'F', 6000)''')

# Commit your changes in the database
conn.commit()
print("Records inserted........")

# Closing the connection
conn.close()

# =================================

#FETCH RECORDS

import psycopg2

# establishing the connection
conn = psycopg2.connect(
    database="mydb", user='postgres', password='password', host='127.0.0.1', port='5432'
)

# Setting auto commit false
conn.autocommit = True

# Creating a cursor object using the cursor() method
cursor = conn.cursor()

# Retrieving data
cursor.execute('''SELECT * from EMPLOYEE''')

# Fetching 1st row from the table
result = cursor.fetchone()
print(result)

# Fetching 1st row from the table
result = cursor.fetchall()
print(result)

# Commit your changes in the database
conn.commit()

# Closing the connection
conn.close()

# =============================================

#FILTERING RECORDS

import psycopg2

# establishing the connection
conn = psycopg2.connect(
    database="mydb", user='postgres', password='password', host='127.0.0.1', port='5432'
)

# Setting auto commit True
conn.autocommit = True

# Creating a cursor object using the cursor() method
cursor = conn.cursor()

# Doping EMPLOYEE table if already exists.
cursor.execute("DROP TABLE IF EXISTS EMPLOYEE")
sql = '''CREATE TABLE EMPLOYEE(
	   FIRST_NAME CHAR(20) NOT NULL,
	   LAST_NAME CHAR(20),
	   AGE INT,
	   SEX CHAR(1),
	   INCOME FLOAT
	)'''
cursor.execute(sql)

# Populating the table
insert_stmt = "INSERT INTO EMPLOYEE(FIRST_NAME, LAST_NAME, AGE, SEX, INCOME) VALUES ( %s, %s, %s, %s, %s)"
data = [('Krishna', 'Sharma', 19, 'M', 2000),
        ('Raj', 'Kandukuri', 20, 'M', 7000),
        ('Ramya', 'Ramapriya', 25, 'M', 5000),
        ('Mac', 'Mohan', 26, 'M', 2000)]
cursor.executemany(insert_stmt, data)

# Retrieving specific records using the where clause
cursor.execute("SELECT * from EMPLOYEE WHERE AGE <23")
print(cursor.fetchall())

# Commit your changes in the database
conn.commit()

# Closing the connection
conn.close()

# ======================================================

#SORTING (ORDERING) RECORDS

import psycopg2

# establishing the connection
conn = psycopg2.connect(
database="mydb", user='postgres', password='password', host='127.0.0.1', port='5432'
)

# Setting auto commit True
conn.autocommit = True

# Creating a cursor object using the cursor() method
cursor = conn.cursor()

# Doping EMPLOYEE table if already exists.
cursor.execute("DROP TABLE IF EXISTS EMPLOYEE")

# Creating a table
sql = '''CREATE TABLE EMPLOYEE(
    FIRST_NAME CHAR(20) NOT NULL,
    LAST_NAME CHAR(20),
    AGE INT, SEX CHAR(1),
    INCOME INT,
    CONTACT INT
)'''
cursor.execute(sql)

# Populating the table
insert_stmt = "INSERT INTO EMPLOYEE(FIRST_NAME, LAST_NAME, AGE, SEX, INCOME, CONTACT) VALUES ( %s, %s, %s, %s, %s, %s)"
data = [('Krishna', 'Sharma', 26, 'M', 2000, 101),
        ('Raj', 'Kandukuri', 20, 'M', 7000, 102),
        ('Ramya', 'Ramapriya', 29, 'F', 5000, 103),
        ('Mac', 'Mohan', 26, 'M', 2000, 104)]
cursor.executemany(insert_stmt, data)
conn.commit()

# Retrieving specific records using the ORDER BY clause
cursor.execute("SELECT * from EMPLOYEE ORDER BY AGE")
print(cursor.fetchall())

# Commit your changes in the database
conn.commit()

# Closing the connection
conn.close()

# ============================================

#UDPATING RECORDS

import psycopg2

# establishing the connection
conn = psycopg2.connect(
    database="mydb", user='postgres', password='password', host='127.0.0.1', port='5432'
)

# Setting auto commit True
conn.autocommit = True

# Creating a cursor object using the cursor() method
cursor = conn.cursor()

# Fetching all the rows before the update
print("Contents of the Employee table: ")
sql = '''SELECT * from EMPLOYEE'''
cursor.execute(sql)
print(cursor.fetchall())

# Updating the records
sql = "UPDATE EMPLOYEE SET AGE = AGE + 1 WHERE SEX = 'M'"
cursor.execute(sql)
print("Table updated...... ")

# Fetching all the rows after the update
print("Contents of the Employee table after the update operation: ")
sql = '''SELECT * from EMPLOYEE'''
cursor.execute(sql)
print(cursor.fetchall())

# Commit your changes in the database
conn.commit()

# Closing the connection
conn.close()

# ==========================================

#DELETING RECORDS

import psycopg2

# establishing the connection
conn = psycopg2.connect(
    database="mydb", user='postgres', password='password', host='127.0.0.1', port='5432'
)

# Setting auto commit false
conn.autocommit = False

# Creating a cursor object using the cursor() method
cursor = conn.cursor()

# Retrieving contents of the table
print("Contents of the table: ")
cursor.execute('''SELECT * from EMPLOYEE''')
print(cursor.fetchall())

# Deleting records
cursor.execute('''DELETE FROM EMPLOYEE WHERE AGE > 25''')

# Retrieving data after delete
print("Contents of the table after delete operation ")
cursor.execute("SELECT * from EMPLOYEE")
print(cursor.fetchall())

# Commit your changes in the database
conn.commit()

# Closing the connection
conn.close()

# ====================================

#LIMIT & OFFSET

import psycopg2

# establishing the connection
conn = psycopg2.connect(
    database="mydb", user='postgres', password='password', host='127.0.0.1', port='5432'
)

# Setting auto commit True
conn.autocommit = True

# Creating a cursor object using the cursor() method
cursor = conn.cursor()

# Populating the table
insert_stmt = "INSERT INTO EMPLOYEE(FIRST_NAME, LAST_NAME, AGE, SEX, INCOME, CONTACT) VALUES ( %s, %s, %s, %s, %s, %s)"
data = [('Krishna', 'Sharma', 26, 'M', 2000, 101),
        ('Raj', 'Kandukuri', 20, 'M', 7000, 102),
        ('Ramya', 'Ramapriya', 29, 'F', 5000, 103),
        ('Mac', 'Mohan', 26, 'M', 2000, 104)]
cursor.executemany(insert_stmt, data)
conn.commit()

# Retrieving single row
sql = '''SELECT * from EMPLOYEE LIMIT 2 OFFSET 2'''

# Executing the query
cursor.execute(sql)

# Fetching the data
result = cursor.fetchall()
print(result)

# Commit your changes in the database
conn.commit()

# Closing the connection
conn.close()

# ==============================================================

#JOINING TABLES

import psycopg2

# اتصال به دیتابیس
conn = psycopg2.connect(
    database="mydb", user='postgres', password='password', host='127.0.0.1', port='5432'
)
conn.autocommit = True
cursor = conn.cursor()

# پاک کردن جدول‌ها اگر وجود دارن
cursor.execute("DROP TABLE IF EXISTS EMP")
cursor.execute("DROP TABLE IF EXISTS CONTACT")

# ساخت جدول CONTACT
cursor.execute("""
    CREATE TABLE CONTACT(
        ID SERIAL PRIMARY KEY,
        PHONE VARCHAR(15),
        EMAIL VARCHAR(50)
    )
""")

# ساخت جدول EMP
cursor.execute("""
    CREATE TABLE EMP(
        ID SERIAL PRIMARY KEY,
        NAME VARCHAR(50),
        CONTACT INT,
        FOREIGN KEY (CONTACT) REFERENCES CONTACT(ID)
    )
""")

# پر کردن CONTACT
cursor.execute("""
    INSERT INTO CONTACT (PHONE, EMAIL) VALUES
    ('0912000001', 'ali@example.com'),
    ('0912000002', 'reza@example.com'),
    ('0912000003', 'sara@example.com')
""")

# پر کردن EMP (هر کارمند به یک CONTACT وصل می‌شود)
cursor.execute("""
    INSERT INTO EMP (NAME, CONTACT) VALUES
    ('Ali', 1),
    ('Reza', 2),
    ('Sara', 3)
""")

# اجرای کوئری JOIN
sql = '''
    SELECT EMP.ID, EMP.NAME, CONTACT.PHONE, CONTACT.EMAIL
    FROM EMP
    INNER JOIN CONTACT ON EMP.CONTACT = CONTACT.ID
'''
cursor.execute(sql)
result = cursor.fetchall()

print("نتیجه JOIN:")
for row in result:
    print(row)

# بستن کانکشن
conn.close()

# =================================================

#DELETE TABLE

import psycopg2

# establishing the connection
conn = psycopg2.connect(
    database="mydb", user='postgres', password='password', host='127.0.0.1', port='5432'
)

# Setting auto commit True
conn.autocommit = True

# Creating a cursor object using the cursor() method
cursor = conn.cursor()

# Doping EMPLOYEE table if already exists
cursor.execute("DROP TABLE emp")
print("Table dropped... ")

# Commit your changes in the database
conn.commit()

# Closing the connection
conn.close()


