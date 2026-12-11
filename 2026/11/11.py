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

arr = readarray("input",split=" ",convert=lambda x:x)

class T:
    def __init__(self,expr):
        self.expr=expr
        # and store the "inverted" expression
        # acc' = acc + X -> acc=acc'-X
        # acc' = X - acc -> acc=X-acc'
#        print(expr)
        if expr[1]=="-":
            self.iexpr = self.expr
        else:
            self.iexpr = ["acc","-",self.expr[2]]
        
    def __str__(self):
        return str(self.iexpr)


class T_if(T):
    def __init__(self,cond,expr):
        super().__init__(expr)
        self.c=cond
        self.c[1]=int(self.c[1])
        # we need to precompute the thing.
        # acc = acc + -8 if acc > 1554
        # x = y -8 if y > 1554
        # y = x + 8 if x > 1546
        # it is the same conditional, we invert the operation, and we add the orig number to the boundary

        try:
            d=int(self.expr[0])
            self.ic=[">"if cond[0]=="<" else "<",d-int(cond[1])]
        except:
            d=int(self.expr[2])            
            self.ic=[cond[0],int(cond[1])+d]

    def __str__(self):
        return (super().__str__()+" if "+str(self.ic))

p=[]
for l in arr:
    # 0-1: fluff
    # 2: acc or num
    # 3: operator
    # 4: acc or num
    # 5-: if present, a conditional
    #     5: if
    #     6-8: the conditional

    if len(l)>5:
        ap = T_if(l[7:],l[2:5])
    else:
        ap = T(l[2:5])
        
    p.append(ap)
    
#pprint([str(x) for x in p])
vu = p[::-1]
pprint([str(x) for x in vu])

def rex(a,e):
    l,o,r=e
    #print(e)
    try:
        l = int(l)
        if o=="-":
            return l-a
        else:
            return l+a
    except:
        r = int(r)
        if o=="-":
            return a-r
        else:
            return a+r
    
    return False
    
acc=set([2026])

for i in vu:
    print(i)
    bacc=set()
#    print("")
#    print("\n--> acc",acc)
#    print("")
    for a in acc:
        n=rex(a,i.iexpr)
        p=rex(n,i.expr)

        if isinstance(i,T_if):
#            print("a",a,"n",n,"p",p,"iic",i.ic,"ic",i.c,"expr",i.expr,"iexpr",i.iexpr)
                    
            if i.ic[0]==">":
                if a>i.ic[1] and p==a:
                    if (i.c[0]=="<" and n<i.c[1]) or (i.c[0]==">" and n>i.c[1]):
                        bacc.add(n)

            else:
                if a<i.ic[1] and p==a:
                    if (i.c[0]=="<" and n<i.c[1]) or (i.c[0]==">" and n>i.c[1]):                    
                        bacc.add(n)

            if (i.c[0]=="<" and a>=i.c[1]) or (i.c[0]==">" and a<=i.c[1]):
                bacc.add(a)
        else:
#            print("BACCn")
            bacc.add(n)
    acc=bacc
    print(len(acc))
    
gap=set([412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447, 448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477, 478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507])
#print(len(gap))
print(len(acc))    
#print("a-g",acc-gap)
#print("g-a",gap-acc)

