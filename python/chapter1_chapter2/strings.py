#Strings

name = "crystal"
print(name.title()) #Crystal
print(name.upper()) #CRYSTAL
print(name.lower()) #crystal

first_name = "crystal"
last_name = "rivas"
full_name = f"{first_name} {last_name}"
print(full_name) #crystal rivas

#f-strings to insert variables into strings
print(f"Hello, {full_name.title()}!") #Hello, Crystal Rivas!

message = f"Hello, {full_name.title()}!"
print(message) #Hello, Crystal Rivas!

#2-3 Use a variable to represent a person's name, and then print a message to that person.
name = 'rey'
print(f"Hello, {name} what are we doing today")
message = "What are we doing today?"
print(f"{name.title()} {message}") #Rey What are we doing today?







