print("this thing fin]ally works") # prints output
print("Giselle Gaytan") # prints output

# Variable + a container for a value (string, integer, flat boolean) 
# a variable behaves as if  it was the value it contains 

name= input ("what is your name") 
# this asks for a string input/ a word / string of characters

print("My first name is" + name)
# the plus sign means I am adding a variable into the sentence 
last_name = input ("what is your last name")
my_last_name = "your last name"
# a string variable 
# a string variable is identified by "" quotation marks 
# a string variable is surrounded by double quotation ""
# or single quotations ''
# whichever one you use you must be consistent
print("my first name is" + name + "my last name is" + last_name)
#number variables-- integers, floats
#integer is a whole number 
#float is a decimal

prompt = int(input("what is your age"))
age = 24 

print(f'my age is {age}') # f string 
# type conversion is when we convert one type to another 

# boolean types
# true or false
sunnyOutside = True  #/ or False
classInSession = True # / or False 
prompt1 = input("is class in session?")
prompt2 = input("Is it sunny outside?")
print(f'class is in session {classInSession}')
print(f'sunny outside? {sunnyOutside}')
# float input 
prompt3 = input("what is the price of Bulls Tickets?")
bullsTickets= 300.00
print(f'the price of Bulls Tickets{bullsTickets}')