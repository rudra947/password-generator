import random as r
import pyperclip
switch=True
while True:
 password=[]
 characters="" 
 length=int(input("how many length of password do you want"))
 upper=input("do you want uppercase in your password (y/n) y for yes and n for no  ").lower()
 small=input("do you want lowecase in your password  (y/n) y for yes and n for no  ").lower()
 num=input("do you want numbers in your password  (y/n) y for yes and n for no  ".lower())
 special=input("do you want to add special characters in your password  (y/n) y for yes and n for no  ").lower()
 if upper=="y":
    characters+="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
 if small=="y":
    characters+="abcdefghijklmnopqrstuvwxyz"
    password.append(r.choice("abcdefghijklmnopqrstuvwxyz"))
 if num=="y":
    characters+="0123456789"
    password.append(r.choice("0123456789"))
 if special=="y":
     characters+="!@#$%^&*"  
     password.append(r.choice("!@#$%^&*"))          

 remaining=length-len(password)
 for i in range(remaining):          
    password.append(r.choice(characters))
 r.shuffle(password)  
 password="".join(password)
        
 print(f"your password is {password}")
 user=input("do you want to save password (y/n) y for yes n for no  ").lower()
 if user=="y":
     pyperclip.copy(password)
 else:
     print("OK")     
 user=input("do you want to make another password (y/n) y for yes n for n  ").lower()
 if user=="y":
     switch=True
 else:
     switch=False      
       
                         
       
       
       
       
   