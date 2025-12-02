import networkx as nx
import numpy as np
import matplotlib
matplotlib.use('TkAgg')


def readdimacs(filename):
    file = open(filename, 'r')
    lines = file.readlines()

    Gd = nx.Graph()

    for line in lines:
        if line[0] == "e":
            vs = [int(s) for s in line.split() if s.isdigit()]
            Gd.add_edge(vs[0] - 1, vs[1] - 1)
    return Gd


Gd = readdimacs('dsjc125.9.col.txt')

rng = np.random.default_rng(12345)  # seed


# bere na vstupu pole barev vrcholu poporade, cislum priradi nahodne barvy a vykresli graf
def plot(Gd, cols):
    k = np.max(cols)
    symbols = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E', 'F']
    colmap = ["#" + ''.join(rng.choice(symbols, 6)) for i in range(k + 1)]

    colors = [colmap[c] for c in cols]
    print(Gd)
    nx.draw(Gd, node_color=colors, with_labels=True)


def generate_random_array(number_of_nodes):
    return [i for i in range(1, 101)][:number_of_nodes]


def is_coloring(Gd, col):
    for u, v in Gd.edges():
        if col[u] == col[v]:
            return False
    return True


plot(Gd, generate_random_array(Gd.number_of_nodes()))

if is_coloring(Gd, generate_random_array(40)):
    print("Valid coloring!")
else:
    print("Invalid coloring!")

print("# vrcholu: ", Gd.number_of_nodes(), "# hran:", Gd.number_of_edges())
