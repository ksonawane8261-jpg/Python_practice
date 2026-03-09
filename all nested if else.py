# 1.wap to check whether the given number is even and greater than 5 num=2
# num=2
# num=eval(input("Enter any number : "))
# if num%2==0:
#     print(f"{num} is even")
#     if num>5:
#         print(f"{num} is greater than 5")
#     else:
#         print(f"{num} is less than 5")
# else:
#     print(f"{num} is odd")


# 2. wap to check the number is odd and check if the number is divisible by 7 n=33
# # n=33
# n=eval(input("enter any number : "))
# if n%2==1:
#     print(f"{n} is odd")
#     if n%7==0:
#         print(f"The number {n} is divisible by 7")
#     else:
#         print(f"The number {n} is not divisible by 7")
# else:
#     print(f"{n} is even")


# 4. wap to validate facebook username and password
# condition --> username:"pythoon" and password : "python masters"

# un=eval(input("enter username to login facebook : "))
# if un=="python":
#     print("Valid username")
#     pswd=eval(input("Enter password : "))
#     if pswd=="python masters":
#         print("valid pasword")
#     else:
#         print("Invalid password")
# else:
#     print("Invaliud username")


# 5. wap to book ticket in book my show
# condition : first it should ask for  thethers name
# then it should  display the movie availables
# then it has to display ticket price and in the ens ticket should be booked

# theters=["PVR","INOX","cinepoli","CTpried"]
# t=eval(input("Enter theter name : "))
# if t in theters:
#     print(f"User selected theter {t}")
#     movies=["Stree 2","Animal","Shaitan","munjya"]
#     m=eval(input("Enter movie name : "))
#     if m in movies:
#         print(f"User selected theter {t} and selected movie {m}")
#         price=[450,350,300,400]
#         amt=eval(input("Enter the ticket price : "))
#         if amt==price[0]:
#             print(f"User selected theter {t} and selected movie {m} and movie ticket price is {amt}")
#         elif amt==price[1]:
#             print(f"User selected theter {t} and selected movie {m} and movie ticket price is {amt}")
#         elif amt==price[2]:
#             print(f"User selected theter {t} and selected movie {m} and movie ticket price is {amt}")
#         elif amt==price[3]:
#             print(f"User selected theter {t} and selected movie {m} and movie ticket price is {amt}")
#         else:
#             print("No ticket is booked")
#     else:
#         print("Enterd Invalid movie name")
# else:
#     print("Enter Invalid theter name")

# 6. wap to find middle element is even or odd   # -------------> ERROR
# s=[3,4,6,7,9,1,5]
# print(len(s))
# mid=s[len(s)/2]
# print(mid)
# if len(s)/2==0:
#     print(f"middle element is even")
# else:
#     print("Its a odd")



# 7. wap to purchase a phone from the shopping apps=["flipcart","amazon"] categories=["Electronics","mobile","fashion","furniture"]
# apps=["flipcart","amazon"]
# a=eval(input("Enter app name : "))
# if a in apps:
#     print(f"User selected {a} app")
#     categories=["Electronics", "Mobile", "Fashion", "Furniture"]
#     c=eval(input("Enter product name : "))
#     if c=="Mobile":
#         print(f"User selected {a} app and selected {c} product")
#     else:
#         print("User selected wrong product")
# else:
#     print("User selected wrong app")

#                  # OR

# apps=["flipcart","Amazon"]
# a=eval(input("Enter app name from where you want to purchase a mobile : "))
# if a in apps:
#     print(f"user selected the app {a} ")
#     categories=["Electronics","Mobile","Fashion","Furniture"]
#     m=eval(input("Enter product name : "))
#     if m==categories[0]:
#         print("You have enterd electronic product")
#     elif m==categories[1]:
#         print("You have entered mobile product")
#     elif m==categories[2]:
#         print("You have entered Fashion product")
#     elif m==categories[3]:
#         print("You have entered furniture product")
#     else:
#         print("Enterd Invalid Input")
# else:
#     print("User selected Invalid Input")


#8. wap to give 10% off only who is purchasing in credit card
 # and min 3 product should purchase and each product price should be more than 500
# mode=eval(input("Enter mode of payment : "))
# if mode=="credit card":
#     print(f"User selected payment mode : {mode}")
#     product=eval(input("Enter number of products you want to buy : "))
#     if product>=3:
#         p1=eval(input("Enter 1st product price : "))
#         p2=eval(input("Enter 2nd product price : "))
#         p3=eval(input("Enter 3rd product price : "))
#
#         if p1>=500 and p2>=500 and p3>=500:
#             ttl=(p1+p2+p3)
#             discount=ttl-(ttl*0.1)
#             print(f"total amount is {ttl} and discounted amount is {discount}")
#         else:
#             print("Product price is less than 500")
#     else:
#         print("User selected less than 3 products")
# else:
#     print("User selected cash payment mode")


# 9. wap to perform list operations user should enter only list data type, if options 1 : pop(), option2 : sort(),option3:clear() Invalid options
# invalid data type

# l=eval(input("Enter data : "))
# if isinstance(l,list):
#     print("User entered list data type")
#     options=[1,2,3]
#     op=eval(input("Enter which option you want to choose : "))
#     if op==1:
#         print(l.pop())
#         print(f"List after poped operation {l}")
#     elif op==2:
#         l.sort()
#         print(f"Sorted list will be : {l}")
#     elif op==3:
#         l.clear()
#         print(f"cleard list will be {l}")
#     else:
#         print("Invalid option")
# else:
#     print("User entered Invalid data type")




#                       # ASSIGNMENT

# 1.