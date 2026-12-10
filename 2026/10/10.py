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
#lines = readlines("input.short")
#printmap(arr)

m=[]
fd = open("input","r")
b=True
while b:
    b = readblock(fd)
    if b:
        b = [[x for x in y] for y in b]
        m.append(b)

for i in m:
    
    printmap(i)


def rutter(arr):

    # find all robots and all targets

    r = findinarray(arr,"@", all=True)
    s = findinarray(arr, "S", all=True)

    def se(a,x,y,v):
        a[y][x]=v
        return True

    [se(arr,x,y,".") for x,y in r]
    [se(arr,x,y,".") for x,y in s]

    cnt=0
    for i in range(len(r)):
        b,p = dijkstra(arr, r[i], stop=s[i])
        printpath(p,background=arr)
        cnt+=len(p)-1

    print(cnt)
    return cnt

mu=1
for i in m:
    mu*=rutter(i)

print(mu)
