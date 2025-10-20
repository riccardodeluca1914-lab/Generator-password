import time
import random
chpw = ("+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890")
scw = int(input(" ciao,di quanti caratteri vuoi la password?"))
pw = ""

for i in range(scw):
    pw += random.choice(chpw)
print("Stiamo creando la tua nuova password...") 
time.sleep(2)   

print(pw)
