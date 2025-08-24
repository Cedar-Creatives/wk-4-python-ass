# File Read & Write 

# Open the input file in read mode
with open("about_me.txt", "r") as f:
    content = f.read()

# Step 2: Modify the content (example: uppercase it)
modified_content = content.upper()

# Step 3: Write the modified content into a new file
with open("modified.txt", "w") as mod_file:
    mod_file.write(modified_content)

print("Modified successfully and saved as modified.txt")
