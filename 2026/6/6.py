import sys
sys.path.append("../..")
from utilities import *
import networkx as nx
import matplotlib.pyplot as plt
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

arr = readarray("input",split="-",convert=lambda x:x)
#lines = readlines("input.short")

import copy

G=nx.Graph()


for i in arr:
    [G.add_edge(i[0],x) for x in i[1].split(",")]
E=copy.deepcopy(G)

boll=True
while boll:
    boll=False
    blap=[]
    for i in G:
        if G.degree(i)!=4:
            blap.append(i)
            boll=True
            
    for i in blap:
        G.remove_node(i)
                    
    if len(G)==1:
        print("part 1:",G.nodes())
        break

G=E

# find the four corners

co=[i for i in G if G.degree(i)==2]
#print(co)
barr=[]
harr=set()
#find two corners and the straight line between them
m=sorted([nx.shortest_path(G,co[0],t) for t in co[1:]],key=lambda x:len(x))
barr.append(m[0])
m=m[0]
harr.update(m)

# now run with it...
while True:
    a = m[0]
    b = m[-1]    
    
    #find the next line
    aN = set(G.neighbors(a))
    bN = set(G.neighbors(b))
    
    #remove nodes already in the "used" set
    aN = aN-harr
    bN = bN-harr
    aN = aN.pop()
    bN = bN.pop()

    m = nx.shortest_path(G,aN,bN)

    barr.append(m)
    harr.update(m)

    if aN in co and bN in co:
        break
    
#print(barr)

a1 = findinarray(barr,"1")
a2 = findinarray(barr,"2")
a3 = findinarray(barr,"3")
a7 = findinarray(barr,"2026")
#print(a1,a2,a3,a7)

#p1=(11,20)
#p2=(10,22)
#p3=(12,20)
p1=(47,30)
p2=(29,59)
p3=(56,35)


X = [list(a1)+[1],list(a2)+[1],list(a3)+[1]]
Y = [list(p1)+[1],list(p2)+[1],list(p3)+[1]]

import numpy.linalg

M=numpy.linalg.solve(X,Y)
#print(X@M)
print((list(a7)+[1])@M)

