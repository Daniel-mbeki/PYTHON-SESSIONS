# # Open a file in read mode
# # .read() to read entire file
# with open("example.txt", "r") as file:
#     content = file.read()
#     print(content)

# # .readline() to read first line
# with open("example.txt", "r") as file:
#     content = file.readline()
#     print(content)

# # .readlines() to read multiple lines and return a list 
# with open("example.txt", "r") as file:
#     content = file.readlines()
#     print(content)

# writing a file using write() function
with open("output.txt", "w") as file:
    file.write("Hello, Python!,-- this is a test file-")