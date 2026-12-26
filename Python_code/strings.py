str = "sydonai"
print("shashank is such a great big guy")
print(str.upper())
print(str.lower())
print(str[0],str[1],str[2],str[3],str[4],str[5],str[-1])

############################################3

print("a","b","c",sep="-")
print("Name:", "shashank", "Score:", 95) # commas add a space between items
print("a", "b", "c", sep="-") # sep changes the separator
print("no new line", end=" ") # end changes what comes after
print("...continued")

#############################################3
name = "SHASHANK"
score = 50
print(name , "scored" , score)
score = 99  
print(name , "scored" , score)


##############################################
from matplotlib.pylab import size


name = "sydon"
net_worth = 200
exp = 2.5
is_successful = True

print(type(name),type(net_worth), type(exp), type(is_successful))
print(size(name), size(net_worth), size(exp), size(is_successful))


#################################################

city = "vijayawada"

print(len(city)) # length of the string

print(city.upper()) # converts string into uppercase
print(city.lower()) # converts string into lowercase

print(city[0]) # prints first index character of the string
print(city[-1]) # prints last index character of the string
print(city[0:6]) # prints characters from 0th index to 6th index of the string

print("wada" in city) # checks if the substring "wada" is present in the string "city"

name = "sarwana"   
greeting = f" Hello {name} , welcome to {city}" #adds the value of the variable name and city to the string greeting
print(greeting) 

print("   kya re bsdk  ".strip()) # removes the leading and trailing whitespace from the string
print("s,k,p,b".split(",")) # splits the string into a list of substrings based on the delimiter ","

#####################################################

a = 17
b = 5
print(a + b) # 22 addition
print(a - b) # 12 subtraction
print(a * b) # 85 multiplication
print(a / b) # 3.4 division ALWAYS gives a float
print(a // b) # 3 floor division: whole part only
print(a % b) # 2 modulus: the remainder
print(a ** 2) # 289 power
print(round(3.14159, 2)) # 3.14

a=10
if(a%2==0):
    print("even") # checks if a number is even or not

######################################################

name = input("Enter your name: ")
age_text = input("what is your age: ")
age = int(age_text) # converts the string input into an integer
print(f"Hello {name}, you are {age} years old.") # prints the name

######################################################

age = int(input("what is your age : "))
print(age)

cgpa = float(input("What is your cgpa : "))
print(f"He is {age} years old and his cgpa is {cgpa}")

######################################################

marks = int(input("Enter your marks : "))
if marks >= 90 and marks <= 100 :
    print("A grade")
elif marks >= 80 and marks < 90 :
    print("B grade")
elif marks >= 70 and marks < 80 :
    print("C grade")
elif marks >100 :
    print("Bane extralu mingutunav ga2")

######################################################

number = int(input("Enter a number: "))
if number % 2 ==0 :
    print(f"{number} is even")
else:   
    print(f"{number} is odd")

######################################################

number = int(input("Enter a number: "))
if number > 0 :
    print(f"{number} is positive")
elif number < 0 :
    print(f"{number} is negative")
else:
    print(f"{number} is zero")

#######################################################

    year = int(input("Enter a year: "))
if year % 4 == 0 :
    if year % 100 == 0 :
        if year % 400 == 0 :
            print(f"{year} is a leap year")
        else:
            print(f"{year} is not a leap year")
    else:
        print(f"{year} is a leap year")

#######################################################


for i in range(5):
    print("round",i) 

for n in range(1,10,2):
    print("odd number : ",n)

for j in range (0,99,5):
    print("multiples of 5 :",j)

######################################################

limit = 5
while (limit > 0):
    print(limit)
    limit = limit - 1
print("Take off initiated")

##############################################

for i in range(10):
    if(i==3):
        continue
    if(i==7):
        break
    print(i)

#############################################
for i in range(10):
    print(i)

for i in range(11):
  print("7 x",i,"=",7*i)

#Print all numbers from 1 to 50. For multiples of 3 print "Fizz", multiples of 5 print 
#"Buzz", multiples of both print "FizzBuzz". (A classic interview question.)

for i in range(51):
    if(i%3!=0 and i%5!=0):
        print(i)
    elif(i%3==0 and i%5==0):
        print("FizzBuzz")
    elif(i%3==0):
        print("Fizz")
    elif(i%5==0):
        print("Buzz")
    
##########################################

score = [45,23,55,1,13]
print("First element of the list :",score[0])
print("last element of the list :",score[-1])
print("length of the list is :",len(score))

score.append(99) #added "99" to the list
score.remove(23) # removed "23" element
score[3]=66 #changed 3rd index element
print("List :",score) # print score

print(f"SUM:",sum(score),"MAX:",max(score),"MIN:",min(score)) # sum , max , min of list
print(sorted(score)) #print elements of list in a order
print(slice(score[1:3])) # exchange position of index 1 element with index 3 element
print(score) # print updated score



#### TUPLES ######
location = (13.45,14.99)
location = (99.99,44.44)
lat , lon = location

print(lat,lon)
    