import os
target = input("Enter IP Address: ")
os.system("ping -c 4 " + target)
result = os.system("ping -c 1 " + target)
if result == 0:
   print("host is UP")
else:
   print("host is Down")
