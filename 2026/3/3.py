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

arr = readarray("input",split="",convert=lambda x:x)
#lines = readlines("input")

# all hashmarks in the array
hm = findinarray(arr,"#",all=True)
#print(hm)

cnt=0

# traverse all candidates
for i in range(len(hm)):
    a = hm[i]
#    print(i)
    
    # check the diagonals
    p = [(a[0]+i,a[1]+i) in hm for i in range(1,len(arr)-max(a[0],a[1]))]

    # no match
    if not sum(p):
        continue

    for ii in range(len(p)):
        if p[ii] and checkpos(arr,a[0]+1+ii,a[1], lambda x:x=="#") and checkpos(arr,a[0],a[1]+1+ii, lambda x:x=="#"):
#            print(a,(a[0]+1+ii,a[1]+1+ii))
            cnt+=1

print("part 1:", cnt)
    
    
