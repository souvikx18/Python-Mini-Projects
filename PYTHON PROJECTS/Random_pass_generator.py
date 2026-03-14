import random
import string
pass_len=9
val=string.printable
'''password = ""
for i in range(pass_len):
    password += random.choice(val)'''


password="".join([random.choice(val) for i in range(pass_len)])



print("Your random password is:",password)
