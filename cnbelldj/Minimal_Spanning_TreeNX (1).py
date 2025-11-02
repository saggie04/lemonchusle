# -*- coding: utf-8 -*-
"""
Created on Wed Oct 15 07:01:39 2025

@author: Workstation
"""

import networkx as nx
import matplotlib.pyplot as plt

#undirected graph
graph=nx.Graph()

'''
graph.add_edges_from([
(0,1,{"weight":7}),
(0,2,{"weight":3}),
(1,2,{"weight":4}),
(1,3,{"weight":9}),
(1,4,{"weight":11}),   
(2,3,{"weight":10}),    
    ])
'''

graph.add_edges_from([
('a','b',{"weight":6}),
('a','c',{"weight":3}),
('b','c',{"weight":12}),
('b','d',{"weight":9}),
('b','e',{"weight":14}),   
('c','d',{"weight":5}),    
    ])

print(graph)

#min_span_tree=nx.minimum_spanning_tree(graph) #Default Kruskal
#min_span_tree=nx.minimum_spanning_tree(graph,algorithm="kruskal")
min_span_tree=nx.minimum_spanning_tree(graph,algorithm="prim")
#min_span_tree=nx.minimum_spanning_tree(graph,algorithm="boruvka")
#dir(nx.minimum_spanning_tree(graph))
#help(nx.minimum_spanning_tree(graph))

print(nx.minimum_spanning_tree.__doc__)

pos=nx.spring_layout(graph,seed=20)
nx.draw_networkx_nodes(graph,pos,node_color="green",node_size=500)
nx.draw_networkx_edges(graph,pos,edge_color="blue",width=2)
nx.draw_networkx_labels(graph,pos,font_size=20,font_family="garamond")

nx.draw_networkx_edge_labels(graph,pos,edge_labels={(u,v):d["weight"] for u,v,d in graph.edges(data=True)})

nx.draw_networkx_edges(min_span_tree,pos,edge_color="orange",width=15,alpha=0.35)
plt.axis("off")
plt.show()
