# # Read a text file and count number of words.
# with open("trisha.txt","r") as f:
#   text=f.read()
#   words=text.split()
#   word_count=len(words)
# print("Number of words in this text file = ", word_count)

# # Write user data to a file and read it back

# name=input("Enter name = ")
# age=input("Enter age = ")

# with open("trisha.txt","w") as f:
#   f.write(f"Name: {name}\n")
#   f.write(f"Age: {age}\n")

# with open("trisha.txt","r") as f:
#   text=f.read()

# print("\nData read from file:")
# print(text)

# str= "Soft Skills"
# print(str[-3::-3])


# for k in range(7,40,6):
#  print ( k , '-')

st='Waterskiing is thrilling!'
print(st.split("i"))