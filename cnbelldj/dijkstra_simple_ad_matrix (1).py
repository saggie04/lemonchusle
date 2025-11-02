# -*- coding: utf-8 -*-
"""
Created on Sat Sep 27 18:13:10 2025
Example- As per Class Notes
Single Source Shortest Path Dijkstra
"""

def graph_adjacency():
    adjacency_matrix=[[0,999,60,999,999,999,999,999],
                      [3,0,999,999,999,999,999,999],
                      [10,8,0,999,999,999,999,999],
                      [999,999,12,0,999,999,999,999],
                      [999,999,999,15,0,25,999,999],
                      [999,999,999,10,999,0,9,14],
                      [999,999,999,999,999,999,0,10],
                      [17,0,999,999,999,999,999,0],
                      ]

    print("Adjacency Matrix Created")
    print(adjacency_matrix)
    return adjacency_matrix

#Create Adjacency Matrix
adjacency_matrixG=graph_adjacency()
print()
print()



start_vertex=4 #Python=4, index starts with 0, node=5
print("Single Source Shortest Path -Dijkstra from start vertex: ",start_vertex)

#Initialize Shortest Path Vector
d_v_shortest_path_vector=[999,999,999,999,0,999,999,999]#dv[4]=0, rest infinity
print("Initial Shortest Path Vector:\n", d_v_shortest_path_vector)

#Initialize Visited Node Vector
s_visited_vector=[0,0,0,0,1,0,0,0] #sv[4]=1, rest unvisited=0
print("Initial vsisited vector:\n",s_visited_vector)



#print("Neighbours of node ",start_vertex+1)
#print(adjacency_matrixG[4],"Len:", len(adjacency_matrixG[4]))



def find_next_nearest(next_l):
   if s_visited_vector[next_l]==0:
    nearest_neigh=999 #Initialize Minimum Cost to Neighbour of next_l
    next_node=0 #Initialize next_node to visit none
    
    #Find next Nearest Neighbour of start_vertex
    for i in range(len(adjacency_matrixG[start_vertex])):
        
        if  s_visited_vector[i]==0 and i!=start_vertex:   
               

               if  nearest_neigh > adjacency_matrixG[start_vertex][i]:
                   #print("Next node: ",i,"cost: ",nearest_neigh)
                   nearest_neigh=adjacency_matrixG[start_vertex][i]
                   next_node=i
               
               print("Visit next node: ",next_node,"cost: ",nearest_neigh)   
               
               #Update the shortest-distance matrix
               d_v_shortest_path_vector[next_node]=nearest_neigh
               #Update the visisted node=1 to explore
               s_visited_vector[next_node]=1
               print(d_v_shortest_path_vector)
               print(s_visited_vector)
                              
               #Explore Neighbour next_node and Update the distance matrix
               for j in range(len(adjacency_matrixG[next_node])):
                   #print("Iteration: ",i)  
                   #print("Explore Neighbours:",j)
                   #print(j,adjacency_matrixG[next_node][j])
                   distance=d_v_shortest_path_vector[next_node]+adjacency_matrixG[next_node][j]
                   if d_v_shortest_path_vector[j]>distance  and next_node!=j:
                       d_v_shortest_path_vector[j]= distance
                       adjacency_matrixG[start_vertex][j]=d_v_shortest_path_vector[j]
                
               print(d_v_shortest_path_vector)
               print(s_visited_vector)
               
    

for i in range(len(s_visited_vector)):
    if s_visited_vector[i]==0 and start_vertex!=i:
     #print(i,s_visited_vector[i])
     find_next_nearest(i)   
     
         
#print(adjacency_matrixG[start_vertex])
print("\n\nFinal Distance Vector and Visited Array: ")
print(d_v_shortest_path_vector)
print(s_visited_vector)