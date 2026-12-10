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

arr = readarray("input.short.2",split="",convert=lambda x:x)
#lines = readlines("input.short")

printmap(arr)
harr = {}

# # is an obstruction; no traces can pass through this tile.
# . is a damaged trace. A trace clearly was supposed to be here, but you can't tell what shape it needs to be.
# | is a vertical trace. It connects to the tiles above and below it.
# - is a horizontal trace. It connects to its left and right.
# F connects to the tile below it and the tile to the right.
# 7 connects to the tile below it and the tile to the left.
# L connects to the tile above it and the tile to the right.
# J connects to the tile above it and the tile to the left.

# "can connect" if this is (direction) from current tile
# north, east, south, west
cc = {"F":[True, False, False, True],
      "7":[True, True, False, False],
      "L":[False, False, True, True],
      "J":[False, True, True, False],
      "-":[False, True, False, True],
      "|":[True, False, True, False],
      "#":[False, False, False, False],
      ".":[True, True, True, True],
      False:[False, False, False, False]}

# this solves the easy ones 
flag=True
while flag:
    flag=False

    borr={}
    borr[0]=createidenticalarray(arr,value=False)
    borr[1]=createidenticalarray(arr,value=False)
    borr[2]=createidenticalarray(arr,value=False)
    borr[3]=createidenticalarray(arr,value=False)
    
    for y in range(len(arr)):
        for x in range(len(arr[0])):

            if arr[y][x]==".":
                g = checkallpos(arr,x,y,lambda x:x)
                #            print("north, east, south, west")
                #            print(g)

                pc=[]
                for i in range(len(g)):

              #      if x==1 and y==0:
              #          print(g)
                    borr[i][y][x]=(cc[g[i]][i])
                    pc.append(cc[g[i]][i])
                    #               print(pc)

                if sum(pc)==2:
                    match pc:
                        case [False, True, True, False]:
                            arr[y][x]="F"
                            flag=True
                        case [False, False, True, True]:
                            arr[y][x]="7"
                            flag=True
                        case [True, True, False, False]:
                            arr[y][x]="L"
                            flag=True
                        case [True, False, False, True]:
                            arr[y][x]="J"
                            flag=True
                        case [True, False, True, False]:
                            arr[y][x]="|"
                            flag=True
                        case [False, True, False, True]:
                            arr[y][x]="-"
                            flag=True

    #pprint(borr)
    
    for i in range(len(arr)):
        m=arr[i]
        arr[i]="".join(arr[i]).replace("F.7","F-7")
        arr[i]="".join(arr[i]).replace("F.J","F-J")
        arr[i]="".join(arr[i]).replace("L.7","L-7")
        arr[i]="".join(arr[i]).replace("L.J","L-J")
        
        arr[i]="".join(arr[i]).replace("-.7","--7")
        arr[i]="".join(arr[i]).replace("-.J","--J")
        
        arr[i]="".join(arr[i]).replace("F.-","F--")
        arr[i]="".join(arr[i]).replace("L.-","L--")
        
        arr[i]="".join(arr[i]).replace("-.-","---")
        if not arr[i]==m:
            flag=True

    arr=transpose(arr)

    for i in range(len(arr)):
        m=arr[i]
        arr[i]="".join(arr[i]).replace("L.F","L|F")
        arr[i]="".join(arr[i]).replace("L.7","L|7")
        arr[i]="".join(arr[i]).replace("J.7","J|7")
        arr[i]="".join(arr[i]).replace("J.F","J|F")
        
        arr[i]="".join(arr[i]).replace("|.7","||7")
        arr[i]="".join(arr[i]).replace("|.F","||F")
        
        arr[i]="".join(arr[i]).replace("L.|","L||")
        arr[i]="".join(arr[i]).replace("J.|","J||")
        
        arr[i]="".join(arr[i]).replace("|.|","|||")
        if not arr[i]==m:
            flag=True

    
    arr=transpose(transpose(transpose(arr)))

    printmap(arr)
    print("----------------------")
    
bt = {"|":2,
      "-":3,
      "F":5,
      "7":7,
      "L":11,
      "J":13
      }

ts=0
for y in range(len(arr)):
    for x in range(len(arr[0])):
        if arr[y][x] in bt:
            ts+=bt[arr[y][x]]*(1+1000*x+y)
            
print("part 1:",ts)
