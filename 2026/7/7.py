import sys
sys.path.append("../..")
from utilities import *
import networkx as nx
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

arr = readarray("input",split=" ",convert=lambda x:x)
#lines = readlines("input.short")
#print(arr)

G=nx.Graph()

p={}
for l in arr:
    match l[2]:
        case "at":
            G.add_node(l[0])
            p[l[0]]=l[0]+" = Pos(("+l[3]+"))"
        case "between":
            G.add_node(l[0])
            p[l[0]] = l[0]+" = " + "("+l[3]+" + "+l[5]+")/2"
            G.add_edge(l[0],l[5])
            G.add_edge(l[0],l[3])
        case _:
            G.add_edge(l[0],l[4])
            p[l[0]] = l[0]+" = "+l[4]+" + ("+l[2].replace("+","")+")"

print("pre:",len(G.nodes()))
n = nx.shortest_path(G,"SHOVEL").keys()
G = G.subgraph(n)
print("post:",len(G.nodes()))
print("")

# some assumption checking on G.
# 
for i in G.nodes():
    # no nodes have more than 3 connections
    assert(G.degree(i)<4)
    # all leaves have a position
    if G.degree(i)==1:
        assert(i in p)


#Generate text representation
text = nx.generate_network_text(G, with_labels=True)

# Print it
for line in text:
    print(line)


class Pos:
    def __init__(self, value):
        self.value = value
        
    def __add__(self,other):

        if other.__class__.__name__=="Pos":
            return Pos(addtuples(self.value,other.value))
        else:
            return Pos(addtuples(self.value,other))
        
    
    def __truediv__(self,other):
        
        if isinstance(other,int):
            return Pos((self.value[0]/other, self.value[1]/other))
        else:
            raise ArithmeticError
        
    def __str__(self):
        return "P(("+str(int(self.value[0]))+","+str(int(self.value[1]))+"))"

# Or just get nodes in BFS order
nodes_in_bfs = [v for u, v in nx.bfs_edges(G, 'SHOVEL')][::-1]
for i in nodes_in_bfs:
#    print (p[i])
    exec(p[i])
    v=eval(p[i].split("=")[1])
#    print(v)
    
print("part 1:",eval(p["SHOVEL"].split("=")[1]))




