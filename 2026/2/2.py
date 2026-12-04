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

arr = ["r"]+readarray("input",split="",convert=lambda x:x)[0]
#lines = readlines("input.short")
#print(arr)

def d(s,a,b):
    t=s.index(b)-s.index(a)
    return t if t>0 else t+len(s)



s="roygbv"

def cost(arr):

    p={}
    for i in s:
        for j in s:
            p[i+j]=d(s,i,j)

#    print("arr:",arr)
    barr=[arr[x]+arr[x+1] for x in range(len(arr)-1)]
#    print("barr:",barr)
    tarr=[p[x] for x in barr]
#    print("tarr:",tarr)
    print(sum(tarr))

cost(arr)
    
q={}    
qq={}

for i in s:
    q[i]=sorted(s,key=lambda x:-d(s,i,x))
    qq[i]=[d(s,i,x) for x in q[i]]

#print(q)

v=arr[1:]
c=arr[0]
p=c
for n in range(1,len(arr)):
#    print("looking at",q[c],qq[c])
    for i in q[c]:
        if i in v:
            v.remove(i)
#            print(c,"pick",i)
            p+=i
            c=i
            break
#print(p)
cost([x for x in p])            
        
    
        
