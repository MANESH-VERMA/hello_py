import os

# Replace "." with any folder path, such as r"C:\Users\YourName\Documents"
directory_path = "/"

try:
  contents = os.listdir(directory_path)
  for item in contents:
    print(item)
except FileNotFoundError:
  print(f"Directory not found: {directory_path}")
except NotADirectoryError:
  print(f"Path is a file, not a directory: {directory_path}")
except PermissionError:
  print(f"Permission denied: {directory_path}")
