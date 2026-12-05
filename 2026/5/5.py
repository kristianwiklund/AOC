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
from itertools import combinations_with_replacement

arr = readarray("input",split=" ",convert=lambda x:x.strip("[]"))
b = arr[0]
print(b)

def parse(s):
    v="0"

    for i in s:
        try:
            if not ">" in i:
                n = int(i)
                v+=str(n)
                continue
            else:
                v=v.replace(i[0],i[3])
        except:
            pass

        match i[0]:
            case "/":
                g = int(v)
                n = int(i[1:])
                g//=n
                v=str(g)
            case "*":
                g = int(v)
                n = int(i[1:])
                g*=n
                v=str(g)
            case "o":
                g = int(v)
                v=format(g, "o")
            case "b":
                v=v[:-1]
                if not v:
                    v="0"
                    
    return int(v)

def g(i,n):

    idx = [0]*n

    for j in range(len(i)**n):
        p = [i[x] for x in idx]
        c=1
        for k in reversed(range(len(idx))):
            idx[k]+=c
            c=0
            if idx[k]>=len(i):
                c=1
                idx[k]=0
               
        yield p
        
        

p={}

for i in g(b,1):
    t = parse(i)
    if t!=0 and (not t in p):
        p[t]=list(i)
for i in g(b,2):
    t = parse(i)
    if t!=0 and (not t in p):
        p[t]=list(i)
for i in g(b,3):
    t = parse(i)
    if t!=0 and (not t in p):
        p[t]=list(i)


s=0
for i in sorted(p.keys()):
    print(i,p[i])
    s+=i

print("part 1:",s)

