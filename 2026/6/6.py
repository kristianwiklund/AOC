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

G=nx.Graph()
for i in arr:
    [G.add_edge(i[0],x) for x in i[1].split(",")]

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

    print(list(nx.shortest_path(G,"1","2026")))
