# File path
file_path = r"C:\Users\Dellibabu\OneDrive\Documents\project2.csv"

# 1. Reading the file
try:
    with open(file_path, "r") as file:
        content = file.read()
        print("File Content:")
        print(content)
except FileNotFoundError:
    print("File not found. It will be created.")

# 2. Writing to the file (overwrites old content)
with open(file_path, "w") as file:
    file.write("NAME,ID,DEPT,AGE\n")
    file.write("Divya,104,AIDS,18\n")

print("\nData written successfully!")

# 3. Appending to the file
with open(file_path, "a") as file:
    file.write("Mahesh,109,Cyber,17\n")
    file.write("Anu,101,CSE,18\n")

print("Data appended successfully!")

# 4. Reading all lines
with open(file_path, "r") as file:
    lines = file.readlines()
    print("\nAll Lines:")
    print(lines)
