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

arr = readarray("input",split=":",convert=lambda x:x)
#lines = readlines("input.short")

def step(s,N):
    a = s[0:N][::-1]
    return (s+a)[1:]

seed=arr[0][1].strip(" ")
pws=int(arr[1][1])
pwl=int(arr[2][1])

print(">"+seed+"<",pws,pwl)

cnt=1
while True:
    seed=step(seed,cnt)
    cnt+=1
    pws-=1
    if pws==1:
        break

pw = seed[0:pwl]
print(pw)
