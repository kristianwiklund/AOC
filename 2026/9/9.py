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


def checkborr(borr,x,y):

    n = checkallpos(borr,x,y, fun=lambda t:t, outofbounds=[False,False,False,False])
    k=[]
    for i in range(4):
        k.append(n[i][i])
    return k

flag=True

from copy import deepcopy

while flag:
    try:
        flag=False
        
        borr=createidenticalarray(arr,value=False)
        morr=createidenticalarray(arr,value=False)
        korr=createidenticalarray(arr,value=False)
        

        # potential connections
        for y in range(len(arr)):
            for x in range(len(arr[0])):
                borr[y][x]=cc[arr[y][x]]

        # potential connections
        for y in range(len(arr)):
            for x in range(len(arr[0])):
                if arr[y][x]==".":
                    morr[y][x]=checkborr(borr,x,y)
                    korr[y][x]=sum(morr[y][x])

        #    print(borr[0][0],morr[0][0],korr[0][0])
        #    print(korr)
        
        for y in range(len(arr)):
            for x in range(len(arr[0])):
                if korr[y][x]==2:
                    ap = [morr[y][x][2],morr[y][x][3],morr[y][x][0],morr[y][x][1]]
                    k = [t for t in cc if cc[t]==ap]
                    k=k[0]
                    arr[y][x]=k
                    flag=True
                    raise Ronk
                elif korr[y][x]==3:
                    # check if there are two "firm" holders and not only dots
                    z = checkallpos(arr,x,y,fun=lambda x:x!=".")
                    # if the positions around us in theory are connectable, we get "true" for each
                    # position (nesw)
                    if sum(z)==2:
                        # exactly two. find which direction we theoretically can connect in
                        ap = [not p for p in z]
                        k = [t for t in cc if cc[t]==ap]
                        # check that the directions are available to us
                        # ap contains the direction we want to connect to
                        # morr contains the directions we can connect to
                        apmorr = [ap[i] and morr[y][x][i] for i in range(4)]
                        if y==0 and x==1:
                            print ("korr",korr[y][x])
                            print ("ap",ap)
                            print ("morr",morr[y][x])
                            print(apmorr)
                            print ("xy",x,y)
                            print ("k",k)
                            print ("cc(k)",cc[k[0]])

                        
                        if sum(apmorr)<=2:
                            arr[y][x]=k[0]
                            flag=True
                            raise Ronk
                        else:
                            arr[y][x]="?"
    except:
        pass



    print("--------------")
    printmap(arr)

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
print("--------------------")

isf=readarray("is.f",split="")
printmap(isf)
matrixdiff(arr,isf)
