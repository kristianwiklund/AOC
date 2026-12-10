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
from functools import cache
#from shapely.geometry.polygon import Polygon
#from shapely import contains

arr = readarray("input.short",split=" ",convert=lambda x:x.strip("[]"))[0]
q=set()

#@cache
def bt(num,d=0):
    global q
    
    s = arr
    v=str(num)
    
    if num in q:
#        print(d)
        return True
    q.add(num)
    
    for i in s:
        v=str(num)
        try:
            if not ">" in i:
                if len(v)==4:
                    bt(int(v),d+1)
                else:
                    n = int(i)
                    v+=str(n)
                    if int(v)>9999:
                        v=num
                    bt(int(v),d+1)
                    continue
            else:
                v=v.replace(i[0],i[3])
                bt(int(v),d+1)
                continue
        except:
            pass

        match i[0]:
            case "/":
                g = int(v)
                n = int(i[1:])
                g//=n
                v=str(g)
                bt(int(v),d+1)
            case "*":
                g = int(v)
                n = int(i[1:])
                g*=n
                v=str(g)
                if len(v)>4:
                    v=str(num)
                bt(int(v),d+1)
            case "o":
                g = int(v)
                v=format(g, "o")
                if len(v)>4:
                    v=str(num)
                bt(int(v),d+1)

            case "b":
                v=v[:-1]
                if not v:
                    bt(0,d+1)
                else:
                    bt(int(v),d+1)
    return True

bt(0)
print(sum(q))

a=set(range(0,10000))
print(a-q)
