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

lines = [int(x) for x in readlines("input")]

f=freqcount(lines)
m=[x[0] for x in sorted(f.items(), key=lambda x:-x[1])]
print(m[0]*m[1]*m[2])
m=[x[0] for x in sorted(f.items(), key=lambda x:x[1])]
print(m[0]*m[1]*m[2])
