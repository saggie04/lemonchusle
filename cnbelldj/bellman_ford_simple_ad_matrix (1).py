# -*- coding: utf-8 -*-
"""
Simple-Bellman-Ford
"""
#Adjacency Matrix #2D List
#Nodes of Graph 0-4
c_x_v=[[0,1,3],
        [0,2,-1],
        [1,0,2],
        [1,3,2],
        [2,1,1],
        [2,3,4],
        [2,4,6],
        [3,1,-2],
        [3,2,2],
        [3,4,-3]
         ]

#Distance Vector
d_v=[0,999,999,999,999]
print("Initial Distance Vector from source 0:",d_v)


    
#Update Distance Vector: Bellman Ford    
#For the Node List
for i in range(5):
    #For the edge list
    for from_x,to_v,cost_x_v in c_x_v:
       #Other than source node re-calculate the d_v 
       if(to_v!=0):
        if d_v[to_v]>d_v[from_x]+cost_x_v:
            d_v[to_v]=d_v[from_x]+cost_x_v
    print("Distance Vector After Iteration :",i, d_v)    
    
print("Final Distance vector from source:0",d_v)            
