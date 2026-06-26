import random
ch = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ123456789!@#$%^&*~"
ln = int(input("Enter length of Password: "))
password = ""
for i in range(ln):
    password += random.choice(ch) 
print("The password is: " + password)    
