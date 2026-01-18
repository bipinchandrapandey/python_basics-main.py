user_Age= int(input("enter your age: "))
if(user_Age<0 or user_Age > 120):
    print("Invalid statement")
    print("you'r not human")
elif(user_Age>=0 or  user_Age<=10):
    print("bachhe sabse achhhe ")
elif(user_Age<18 or user_Age>10):
    print("teenager's you can't vote" )

else:
    print("you can vote: ") 