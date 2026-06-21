save_u="king"
save_p="0123king"

u=input("Enter Your Username : ")
p=input("Enter Your Password : ")

if u==save_u:
    if p==save_p:
        print("Access Granted!!!")
    else:
        print("Password dosent match.")
        
else:
        print("Sorry! User not found.")
