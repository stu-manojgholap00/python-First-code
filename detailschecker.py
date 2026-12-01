#this is my 3rd program of Python 
#Program is related to simple topic details checker
name=None
collage=None
city=None
f_name=None
print("=======================================")
print("==========fill formm===================")
name=input("Enter Name of student=")
f_name=input("Enter Name of father=")
collage=input("Enter COllage Name=")
city=input("Enter city Name=")
#all details are accepted from user.
print("======================================")
choice=None
choice=int(input("Enter your choice to display details 1 for yes "))
if choice == 1 :
    print("Name=" , name)
    print("Father Name=" , f_name)
    print("City=" , city)
    print("Collage=" , collage)
else :
    print("Thank You !!!")