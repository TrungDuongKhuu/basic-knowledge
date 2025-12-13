import matplotlib.pyplot as plt
import networkx as nx

class WeightedGraph:
    def __init__(self, edges):
        self.G = nx.Graph()
        self.add_edges(edges)

    def add_edge(self, edge):
        self.G.add_edge(edge[0], edge[1], weight=edge[2])

    def add_edges(self, edges):
        for edge in edges:
            self.add_edge(edge)

    def draw_graph(self):
        pos = nx.spring_layout(self.G)
        nx.draw(self.G, pos, with_labels=True, node_color='lightblue', font_weight='bold', node_size=1000, font_size=15)
        edge_labels = {(u, v): d['weight'] for u, v, d in self.G.edges(data=True)}
        nx.draw_networkx_edge_labels(self.G, pos, edge_labels=edge_labels, font_size=12)
        plt.title('Weighted Graph')
        plt.show()

        weighted_adj_matrix = nx.adjacency_matrix(self.G, weight='weight').todense()
        print("Weighted Adjacency Matrix:")
        print(weighted_adj_matrix)

# Sử dụng lớp WeightedGraph
#Ex 2
print("Ex 2: ")
edges_one = [('a', 'c', 3), 
        ('a', 'e', 1), 
        ('b', 'c', 5), 
        ('b', 'd', 3), 
        ('c', 'd', 1), 
        ('d', 'e', 2)]

edges_two = [('a', 'f', 1), 
        ('a', 'e', 1), 
        ('b', 'c', 5), 
        ('b', 'd', 3),
        ('c', 'd', 1), 
        ('c', 'e', 5), 
        ('d', 'e', 2),
        ('d', 'f', 3),
        ('e', 'f', 6)]

graph = WeightedGraph(edges_one)
graph.draw_graph()

graph = WeightedGraph(edges_two)
graph.draw_graph()

#Ex 3 
print()
print("Ex 3: ")
edges_three = [('A', 'C', 5), 
              ('A', 'D', 3), 
              ('B', 'C', 3), 
              ('B', 'D', 2), 
              ('C', 'D', 1), 
              ('C', 'E', 3),
              ('D', 'E', 1), 
              ('D', 'F', 3), 
              ('E', 'F', 4)]

edges_four = [('A', 'C', 2), 
              ('A', 'D', 3), 
              ('A', 'E', 3), 
              ('B', 'C', 3),
              ('B', 'D', 2), 
              ('C', 'D', 2), 
              ('C', 'E', 8),
              ('C', 'F', 6),
              ('D', 'F', 5),
              ('E', 'F', 3)]

graph = WeightedGraph(edges_three)
graph.draw_graph()

graph = WeightedGraph(edges_four)
graph.draw_graph()


print("Ex 4: ")
def toLoE(A):
    edges = []
    n = len(A)
    for i in range(n):
        for j in range(i, n): 
            if A[i][j] != 0:
                edges.append((i, j, A[i][j]))
    return edges

A = [
    [0, 3, 5, 2],
    [0, 0, 2, 0],
    [0, 0, 0, 3],
    [0, 0, 0, 0]]

edges = toLoE(A)
print("List of Edges:")
print(edges)

print("Ex 5:")
G = nx.DiGraph()
# Add nodes
G.add_nodes_from(["Multicellular organisms",
                  "Animals",
                  "Plants",
                  "Fungi",
                  "Yeasts",
                  "Mammals",
                  "Reptiles",
                  "Rodents",
                  "Primates",
                  "Apes",
                  "Squirrels",
                  "Oaks",
                  "Coconut trees",
                  "Grasses",
                  "Mushrooms",
                  "Molds"])

# Add edges
edges = [("Animals", "Multicellular organisms"),
        ("Plants", "Multicellular organisms"),
        ("Fungi", "Multicellular organisms"),
        ("Yeasts", "Fungi"),
        ("Mammals", "Animals"),
        ("Reptiles", "Animals"),
        ("Rodents", "Animals"),
        ("Primates", "Mammals"),
        ("Apes", "Primates"),
        ("Squirrels", "Rodents"),
        ("Oaks", "Plants"),
        ("Coconut trees", "Plants"),
        ("Grasses", "Plants"),
        ("Mushrooms", "Fungi"),
        ("Molds", "Fungi")]

G.add_edges_from(edges)

# Draw the graph
pos = nx.spring_layout(G, seed=42) 
nx.draw(G, pos, with_labels=True, node_size=1200, node_color="skyblue", font_size=10, font_weight="bold")
plt.title("Relation of Biological Terms")
plt.show()
