import random
import images

print("select one of the below charecters\n")
print("0.Rock\n1.Scissor\n2.Paper\n3.Exit")

print("Enjoy the game😈😈")
while True:
    modes =["Rock","scissor","paper"]
    user_choice = int(input("select the number between 0 to 3: "))
    if user_choice==3:
        print("exiting the game")
        break
    elif user_choice not in [0,1,2]:
        print("enter valid number")
        # continue
    else:
        comp_choice=random.randint(0,2)
        if user_choice ==comp_choice:
            print("match draw")
            print(images.sym[user_choice])
            print(images.sym[comp_choice])
        elif (
            (user_choice==0 and comp_choice==1) or
            (user_choice==1 and comp_choice==2) or
            (user_choice==2 and comp_choice==0) 
            ):
            print(f"user's {modes[user_choice]} wins")
            print("computer lost 🤣🤣🤣")
            print(images.sym[user_choice])
            print(images.sym[comp_choice])
        else:
            print(f"computer's {modes[comp_choice]} wins")
            print("user lost 🤣🤣🤣")
            print(images.sym[user_choice])
            print(images.sym[comp_choice])
            

            




