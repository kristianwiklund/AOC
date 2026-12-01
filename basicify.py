import sys
sys.path.append("../..")
from utilities import *

lines = readlines("input.short")

c=0
ln=1000
for l in lines:
    if not c%10:
        print ("\n",ln,"DATA",l,end="")
        ln+=10
    else:
        print (",",l,end="")
    c+=1

print("")
    
