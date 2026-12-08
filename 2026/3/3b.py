import sys
sys.path.append("../..")
from utilities import *
from pprint import pprint
import networkx as nx

arr = readarray("input",split="",convert=lambda x:x)
pprint(arr)
# we are moving from the top downwards. This means that there can be no matches ABOVE the current Y
# there can, however, be matches to the right on the same row, or to the left below
def cfs(arr,x,y):

    print("\n--> CFS",x,y)
    narr = findinarray(arr,"#",all=True)
    narr = [t for t in narr if t[1]>y or (t[1]==y and t[0]>x)]
    barr = [distance(t,(x,y)) for t in narr]
    cnt=0
    
    if len(barr)==0:
        return False

    print("narr",narr)
    print("barr",barr)

    rarr=set(barr)
    print("rarr",rarr)

    for r in rarr:
        p = [narr[i] for i in range(len(narr)) if barr[i]==r]
        print("r:",r,"p:",p)
        if len(p)<2:
             continue
        
         #        print("candidate set",p,len(p))
        # p is a set of potential points matching a square
        q = [subtuples(t,(x,y)) for t in p]
        print("translatedxs:",q)
        # if the distance is symmetrically rotated, it is a potential match
        #s = [topolar(t[0],t[1],deg=True,decimals=1) for t in q]
        #print("pol:",s)
        from itertools import combinations

        for a,b in combinations(q,2):
            print ("checking",a,b)
            if ((abs(a[0])==abs(b[0])) and (abs(a[1])==abs(b[1]))) or ((abs(a[0])==abs(b[1])) and (abs(a[1])==abs(b[0]))):
                # matching corners
                # now check if we have a third /fourth/ hashmark in the right location
                pp = addtuples((x,y),addtuples(a,b))
                if pp in narr and distance(a,b)==distance((x,y),pp):
                    cnt+=1
                
    return cnt


    
def checkforsquares(arr,y,x):
    # so we have a point with a hashmark
    # the maximum distance _across_ the square is from the hashmark to the edges.
    # so we will check for hashmarks that might fit in a spiral from the outside and in
    cnt=0
    for y in range(len(arr)):
        for x in range(len(arr[0])):
            if arr[y][x]=="#":
                cnt+=cfs(arr, x, y)

    return cnt

print(checkforsquares(arr,0,0))
