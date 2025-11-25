#write a python script that keep asking user for there favorite color until they type 'stop'

def favorite_color():
    color  = ""
    while color  != "stop":
        color = input("Enter your favorite color (type 'stop' to end):\n")
    print("Thank you for sharing your time!")
    
favorite_color()


             