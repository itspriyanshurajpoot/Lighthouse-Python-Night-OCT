import mysql.connector

def createConnection():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='priyanshu',
            database='class_db'
        )

        print("Connection successfully...")
        return connection
    except Exception as e:
        print(f"{e}")

def createTable():
    connetion = createConnection()
    cursor = connetion.cursor()
    query = """
        CREATE TABLE student(
            student_id INT primary key auto_increment,
            name VARCHAR(30),
            age INT
        )
    """

    cursor.execute(query)
    print("Table created successfully...")

def insertData():
    connection = createConnection()
    name = input("Enter the name : ")
    age = int(input("Enter the age : "))
    cursor = connection.cursor()
    query = "INSERT INTO student(name, age) VALUES (%s, %s)"

    cursor.execute(query, (name, age))
    row = cursor.rowcount
    connection.commit()
    print(f"{row} inserted..")


def selectData():
    connection = createConnection()
    cursor = connection.cursor()
    query = "Select * from student"
    cursor.execute(query)

    data = cursor.fetchall()
    print(data)


# createTable()
# insertData()
selectData()