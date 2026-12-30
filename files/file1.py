# File : It is a collection of related data.
# There are two types of file
# 1. Text file (.txt, .py, .java)
# 2. Binary file (image, audio, video)

# Create file
# file = open('C:\\Seed\\Light-house\\Python-Night-Oct\\loops\\demo.txt', mode='x') # x -> create file mode , Absolute position
# file = open('.\\..\\loops\\demo.txt', mode='x') # Relative position



# Write data (mode= 'w')
# content = input("Enter the content ")
# file = open('demo.txt', mode='w') # It will open the existing file in write mode. It will replace the existing data with new data. If the file doesn't exists it will create the new file and write the content inside it. 
# file.write(content)

# Append mode : It will write the new content without erasing the previous data.
# file = open('demo.txt', mode='a')
# file.write(f"\n{content}")

# Read mode
# file = open('demo.txt', 'r')
# content = file.read()
# print(content.count('o'))
# file.close()


# os module -> This module help us to handle files
import os
try:
    os.remove('./../loops/demo.txt') # It will delete the file
    print("File deleted...")

except Exception as e:
    print(f"{e}")

# Create directory
# os.mkdir('./../new_dir')
# print("Directory created..")

# Rename directory
# os.rename('./../new_dir', './../upd_dir')

# Delete directory
os.rmdir('./../upd_dir')