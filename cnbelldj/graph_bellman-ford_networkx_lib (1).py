'''
Bellman-Ford-Template
Document for graph libraries with NetworkX
#Global Declaration of Graph, Nodes, Edges, Weights
#The Algorithm Terminates when n-1 of the n vertices are in visited
'''

import networkx as nx


#Step-0. Create list of nodes 
num_vertex=8
list_of_nodes=[]
for i in range(num_vertex):
    list_of_nodes.append(i)
    
#print(list_of_nodes)

#print("main: Step-1 Create Directed Graph")
graph_bellman = nx.DiGraph()
graph_bellman.add_nodes_from(list_of_nodes)


#print("add_weighted_edges(): Add Edges....\n")
graph_bellman.add_weighted_edges_from([(1,0, 300)])
graph_bellman.add_weighted_edges_from([(2,0, 1000)])
graph_bellman.add_weighted_edges_from([(2,1, 800)])
graph_bellman.add_weighted_edges_from([(3,2, 1200)])
graph_bellman.add_weighted_edges_from([(4,3, 1500)])
graph_bellman.add_weighted_edges_from([(4,5, 250)])
graph_bellman.add_weighted_edges_from([(5,3, 1000)])
graph_bellman.add_weighted_edges_from([(5,6, 900)])
graph_bellman.add_weighted_edges_from([(5,7, 1400)])
graph_bellman.add_weighted_edges_from([(6,7, 1000)])
graph_bellman.add_weighted_edges_from([(7,0, 1700)])
print(graph_bellman)


######################################
def num_nodes_edges():
    #Number of Nodes and Edges
    
    
    no_of_nodes=graph_bellman.number_of_nodes()
    no_of_edges=graph_bellman.number_of_edges()
    #print("Nodes: ",no_of_nodes,"Edges:",no_of_edges)
    #return list(no_of_nodes,no_of_edges)
    return no_of_nodes

##################################### Bellman-Ford Main Function  #############





start_vertex_main=4
infinite_distance=9999
distance_vector=[] #Distance Vector


print("Bellman-Ford:....")

get_nodes=num_nodes_edges()
#print("Number of Nodes of Graph...",get_nodes)

#Initialize the distance vector
for i in range(get_nodes):
    distance_vector.append(infinite_distance)
    
#Start vertex distance=0
distance_vector[start_vertex_main]=0
print("Initial Distance Vector: ",distance_vector)
#Initialize the visited_vector-other nodes not visisted
    

#Get the edge-list
list_tuple_edge=graph_bellman.edges()
#print(graph_bellman.get_edge_data(1, 0),graph_bellman[1][0]['weight'])

for iteration in range(get_nodes):
    for u,v in list_tuple_edge:
        #print("from:",u,"to:",v,"weight:",graph_bellman.get_edge_data(u, v))
        updated_distance=distance_vector[u]+graph_bellman[u][v]['weight']
        if distance_vector[v]> updated_distance:
            distance_vector[v]= updated_distance
        
    print("Iteration:",iteration,"Distance Vector:",distance_vector)


print("Final Distance Vector:",distance_vector)

