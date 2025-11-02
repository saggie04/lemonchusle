"""
Created on Wed Oct 15 07:01:39 2025
Example-: Horwitz
@author: Atrayee Gupta
"""

import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

#Undirected graph
graph=nx.Graph()

#Add edges with weights
graph.add_edges_from([
(2,1,{"weight":300}),
(3,1,{"weight":1000}),
(3,2,{"weight":800}),
(4,3,{"weight":1200}),
(5,4,{"weight":1500}),
(5,6,{"weight":250}),   
(6,4,{"weight":1000}),
(6,7,{"weight":900}),
(6,8,{"weight":1400}),
(7,8,{"weight":1000}),
(8,1,{"weight":1700}),    
    ])


#Print graph statistics (V,E)
print(graph)

#To calculate SSSP with Dijkstra: use source vertex=5
source=5


#single_source_dijkstra(G, source, target=None, cutoff=None, weight="weight")
#Source-
#Target-Single node or None:computes shortest path to All nodes
#Cutoff-If cutoff is provided, only return paths with summed weight <= cutoff.
#Weight-
length,shortest_path=nx.single_source_dijkstra(graph, source,weight="weight")


#####################################################
def draw_graph(node):
    #Draw- Create Axes Object
    #Two Axes will be created, axes[0] for the main graph, axes[1] for the shortest path
    num_nodes=2
    fig,axes=plt.subplots(num_nodes,1,layout="constrained",figsize=(4.0,4.0))
    #Draw the graph for the main graph
    pos=nx.spring_layout(graph,seed=20)
    nx.draw_networkx_nodes(graph,pos,node_color="green",node_size=100,ax=axes[0])
    nx.draw_networkx_edges(graph,pos,edge_color="blue",width=2,ax=axes[0],label="Dijkstra")
    nx.draw_networkx_labels(graph,pos,font_size=10,font_family="garamond",ax=axes[0],clip_on="False")
    nx.draw_networkx_edge_labels(graph,pos,ax=axes[0],edge_labels={(u,v):d["weight"] for u,v,d in graph.edges(data=True)})
    
    axes[0].legend()
    axes[0].set_title("Main Graph")
    axes[0].set_xticks(np.arange(0,1,0.5))
    axes[0].set_yticks(np.arange(0,1,0.5))
     
    neighbour_list=shortest_path[node]
    neigh_list_size=len(shortest_path[node])
    #Create a tuple pairs for the neighbours from source to node
    edge_list=[]
    print("From:",source,"To:",node, "Shortest-Path-Length :",length[node])
    print("Length of neighbourlist:",neigh_list_size,"Neighbour Path:",shortest_path[node])
     
    #Now create edge pairs with each list
    for i in range(neigh_list_size):
         if i<neigh_list_size-1:
             u=neighbour_list[i]
             v=neighbour_list[i+1]
             weights=graph[u][v]
             tuples_neigh=(u,v,weights)
             edge_list.append(tuples_neigh)
    
    print("Node:",node,"Edge_list: ",edge_list)
    ##Add the weights as per main-graph
   
    #Create another graph with the neighbours from source to node
    path_graph=nx.Graph(node=neighbour_list)
    path_graph.add_edges_from(edge_list)
    print("Sub-graph:from",source,"to:", node, path_graph)
    
    #Draw the subgraph
    nx.draw_networkx_nodes(path_graph,pos,node_color="orange",node_size=150,ax=axes[1])
    nx.draw_networkx_labels(path_graph,pos,font_size=12,font_family="garamond",ax=axes[1])
    nx.draw_networkx_edges(path_graph,pos,edge_color="blue",width=2,ax=axes[1],label='%s to %s \nLength=%s'%(source,node,length[node]))
    
    nx.draw_networkx_edge_labels(path_graph,pos,ax=axes[1],edge_labels={(u,v):d["weight"] for u,v,d in path_graph.edges(data=True)})
    axes[1].legend()
    axes[1].set_title("Sub-Graph from %s to %s"%(source,node))
    
    
    
    
###############################Main#########################
#Print The shortest Distance
for node in [1,2,3,4,6,7,8]:
 
 neighbour_list=shortest_path[node]
 neigh_list_size=len(shortest_path[node])
 
 
 print("From:",source,"To:",node, "Shortest-Path-Length :",length[node])
 print("Length of neighbourlist:",neigh_list_size,"Neighbour Path:",shortest_path[node])


#Here take any neighbour node
#Call the draw_graph(node)
neigbour_node=1
draw_graph(neigbour_node)


 
    
 
    





