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

@cache
def bt(num):

    if num==0:
        return True
    if num<0:
        return False
    
    n = str(num)
    #print(n)
    for i in arr:
#        print(i)
        try:
            v = int(i)
            if n[-1]==str(v):
                x=n[:-1]
                ap=bt(int(x))
                if ap:
                    return ap
        except:
            pass

        if "->" in i:
            x = n.replace(i[3],i[0])
            ap=bt(int(x))
            if ap:
                return ap
        else:
            match i[0]:
                case "o":
                    x = format(num,"o")
                    ap=bt(int(x))
                    if ap:
                        return ap
                case "/":
                    x = num*int(i[1])
                    if x>9999:
                        continue
                    ap=bt(x)
                    if ap:
                        return ap
                case "*":
                    x = num // int(i[1])
                    ap = bt(x)
                    if ap:
                        return ap
    return False
            
    
    
s=0
for i in range(10000):
    x=bt(i)
    if x:
        s+=i
        print (i)

print(s)
