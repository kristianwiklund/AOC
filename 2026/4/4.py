import sys
sys.path.append("../..")
from utilities import *
#import networkx as nx
#import matplotlib.pyplot as plt
#from copy import deepcopy
from pprint import pprint
#from sortedcontainers import SortedList
#from sortedcontainers import SortedDict
#from sortedcontainers import SortedSet
#import numpy as np
#import scipy
#from functools import cache
#from shapely.geometry.polygon import Polygon
#from shapely import contains

#arr = readarray("input.short",split="",convert=lambda x:x)
lines = readlines("input")

def trymatch(p,l):

    # chunk the remaining string into pieces
    t = l+"?"*(len(p)-len(l)%len(p))
    t = chunk_string(t,len(p))
    t = transpose(t)

    n = [set(x) for x in t]
    for i in n:
        try:
            i.remove("?")
        except:
            pass


    # if we have more than a single color and a wildcard in a group, it cannot be matched by any means
    y=[len(x)<=1 for x in n]
    if False in y:
        return False

    # match the pattern to the groups
    for i in range(len(p)):
        if p[i]=="?":
            continue
        if not p[i] in n[i]:
            return False
    
    return True

cnt=0
for l in lines:
    
    oc=cnt

    for i in range(1,len(l)+1):
        ap = l[:i]
        if trymatch(ap,l):
            cnt+=i
            break

    if oc==cnt:
        print("bugger")
            
print(cnt)

mek = "".join(lines)

for i in range(1,len(mek)+1):
    ap = mek[:i]
    if trymatch(ap,mek):
        print(i)
        break

print("teh")

