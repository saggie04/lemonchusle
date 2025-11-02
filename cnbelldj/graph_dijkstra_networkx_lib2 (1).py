'''
Dijkstra-Template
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

#print("main()ain: Step-1 Create Directed Graph")
graph_dijkstra = nx.DiGraph()
graph_dijkstra.add_nodes_from(list_of_nodes)


#print("add_weighted_edges(): Add Edges....\n")
graph_dijkstra.add_weighted_edges_from([(1,0, 300)])
graph_dijkstra.add_weighted_edges_from([(2,0, 1000)])
graph_dijkstra.add_weighted_edges_from([(2,1, 800)])
graph_dijkstra.add_weighted_edges_from([(3,2, 1200)])
graph_dijkstra.add_weighted_edges_from([(4,3, 1500)])
graph_dijkstra.add_weighted_edges_from([(4,5, 250)])
graph_dijkstra.add_weighted_edges_from([(5,3, 1000)])
graph_dijkstra.add_weighted_edges_from([(5,6, 900)])
graph_dijkstra.add_weighted_edges_from([(5,7, 1400)])
graph_dijkstra.add_weighted_edges_from([(6,7, 1000)])
graph_dijkstra.add_weighted_edges_from([(7,0, 1700)])
print(graph_dijkstra)
def num_nodes_edges():
    #Number of Nodes and Edges
    
    
    no_of_nodes=graph_dijkstra.number_of_nodes()
    no_of_edges=graph_dijkstra.number_of_edges()
    #print("Nodes: ",no_of_nodes,"Edges:",no_of_edges)
    #return list(no_of_nodes,no_of_edges)
    return no_of_nodes



###############################################
def adjacency_list_start(start_vertex):
    #print("\n\n adjacency_list_start(start_vertex): Step-7 Nested Lists for Starting Vertex for Adjacency List Directed Graph")

    #Put inside 3D array or Lists
    adjacent_start=[]#2D lists

    for nodes, neighbours in graph_dijkstra.adj.items():
        for neighbours, edge_attributes in neighbours.items():
            if nodes==start_vertex:
                weight=edge_attributes['weight']
            
                adjacent_start.append([nodes,neighbours,weight])
    #print("Nodes: Neighbours: Weight: ",adjacent_start)
    
    return adjacent_start

###################################
def  adjacency_list_all():

    #print("\n\nadjacency_list_all(): Step 8-Adjacency nodes: for all")
    #Put inside 3D array or Lists
    adjacent_all=[]#2D lists
    
    for nodes, neighbours in graph_dijkstra.adj.items():
        for neighbours, edge_attributes in neighbours.items():
                weight=edge_attributes['weight']
                adjacent_all.append([nodes,neighbours,weight])
    #print("Nodes: Neighbours: Weight: ",adjacent_all)
    
    return adjacent_all
###################################

def sorted_weight_neigh_start_tuple(start_vertex):

    
    start_node_list=adjacency_list_start(start_vertex)
    
    #Create an empty Dictionary
    weights_of_start={} #Used a dictinary to collect the neighbours and 
    
    
    for i,j,k in start_node_list:
        #print(i,j,k)
        weights_of_start[j]=k
    
    #print("Node-4",weights_of_start)    
    
    #Create a sorted Start-vertex dictionary with its weight:
    sorted_dict_start_value1=sorted(weights_of_start.items(), key=lambda item: item[1])#Sort by value-weight    
    #print("\nSort-Method-1: Returns a list of Tuples with sorted order of values-weights",sorted_dict_start_value1)
    
    sorted_dict_start_key1=sorted(weights_of_start.items(), key=lambda item: item[0])#Sort by key-neighbour    
    #print("\nSort-Method-1: Returns a list of Tuples with sorted order of Keys-Neighbours",sorted_dict_start_key1)
    
    
    return sorted_dict_start_value1
    #return sorted_dict_start_key1
#################################################

def sorted_weight_neigh_all_tuple(take_node):
    #Individual nodes and sort them by value of weights
    import operator
    #add_weighted_edges()
    
    all_node_list=adjacency_list_all()#Returns the list of all nodes-adjacent neighbours and weights
    
    #print("Step-12 Printing All nodes, neighbours,weights: ")
    set_node=take_node
    set_neighbour_weight={}#Dictionary
    
    #Putting the items in Dictionary based on individual vertex
    for i,j,k in all_node_list:
        #For a particular node there can be different neighbours
        #Put for single vertex different neighbours & weights in dictionary
        
        if i==take_node:
            #print(i,j,k)#No Dictionary
            set_neighbour_weight[j]=k #Put inside Dictionary
            
    #print("Node:",take_node,",Dict Neigbours-Weights-Unsorted: ",set_neighbour_weight)        
    
    #Sorted Method : Takes dictioanry as input, Items of dictionary are sorted by value 
    #Output: List consisting of tuple pairs in sorted order of their value=weight
    #Sorting the list by value==weight item[1], index1= value, in this case weight
    
    sorted_node1=sorted(set_neighbour_weight.items(), key=lambda item : item[1])
    #print("First Method-1: No Operator- Sorted: ",sorted_node1)
    
    sorted_node2=sorted(set_neighbour_weight.items(),key=operator.itemgetter(1))
    #print("Second Method-2: With Operator- Sorted: ",sorted_node2)
    
    return sorted_node1 #Return the list containing tuples (neighbour, weight)
    #return sorted_node2 #Return the list containing tuples (neighbour, weight)

##################################### Dijkstra Main Function  #############
start_vertex_main=4
infinite_distance=9999
distance_vector=[] #Distance Vector
visited_vector=[] #Visited Vector
parent_order=[]#Order of visited nodes
print("Dijkstra-1:....")

get_nodes=num_nodes_edges()
#print("Number of Nodes of Graph...",get_nodes)

#Initialize the distance vector
for i in range(get_nodes):
    distance_vector.append(infinite_distance)
    
#Start vertex distance=0
distance_vector[start_vertex_main]=0
print("Initial Distance Vector: ",distance_vector)
#Initialize the visited_vector-other nodes not visisted
for i in range(get_nodes):
    visited_vector.append(0)
    
#Start vertex visit=1
visited_vector[start_vertex_main]=1
print("Initial Visited Vector: ",visited_vector)

parent_order.append(start_vertex_main)
#print("Parent Visited Vector: ",parent_order)

#As per minimum weight from starting vertex
def dijkstra():    
    get_sorted_neighbours=sorted_weight_neigh_start_tuple(start_vertex_main)
    #print("Call-to-Dijkstra:",get_sorted_neighbours)
    #print(get_sorted_neighbours)
 
    for start_neigh,start_neig_wt in get_sorted_neighbours:
       #print("Before:",start_neigh,"Source-to-others:\n",get_sorted_neighbours)
       next_neigh=start_neigh
       
      
      
       if visited_vector[next_neigh]==0     : 
        #print("\n\nNext Node to Visit: ",next_neigh)  
        #Put the distance_vector[next_neigh]=j, Weight of smallest vertex
        #print("Update the distance vector from start vertex")
        distance_vector[next_neigh]=start_neig_wt
        #Update Edge Weight
        visited_vector[next_neigh]=1
        parent_order.append(next_neigh)

        print("\nStart exploring next-neighbour: ",next_neigh)
        
        returned_tuples_neighbour=sorted_weight_neigh_all_tuple(next_neigh)
        
        for next_nbr_neigh,next_weight in returned_tuples_neighbour:
            print("For node:",next_neigh,"Neighbour:",next_nbr_neigh, "Weight: ",next_weight)
            #Update the distance vector of the node
       
       
            distance=distance_vector[next_neigh]+next_weight
            
            if distance_vector[next_nbr_neigh] > distance:
                distance_vector[next_nbr_neigh] = distance
                #Update the edge matrix from start vertex
                graph_dijkstra.add_weighted_edges_from([(start_vertex_main,next_nbr_neigh, distance)])
                print("Updated Distance Vector: ",distance_vector)
                #print("Updated Visited Vector: ",visited_vector)
                #print("Updated Graph: ",graph_dijkstra)
            else:
                print("DV Not updated: ","Old:",distance_vector[next_nbr_neigh],"New:",distance)
        get_sorted_neighbours=sorted_weight_neigh_start_tuple(start_vertex_main)
        #print("After:",start_neigh,"Source-to-others:\n",get_sorted_neighbours)
        dijkstra()


count_ones=0
for i in visited_vector:
      if i==1:
       count_ones=count_ones+1
      else:
          count_ones=count_ones+1
          dijkstra()
          

if count_ones==get_nodes:
    print("Final Distance Vector: ",distance_vector)
    #print("Final Visited Vector: ",visited_vector)
    #print("Parent  Vector: ",parent_order)

