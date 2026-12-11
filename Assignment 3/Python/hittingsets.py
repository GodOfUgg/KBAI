def run_hitting_set_algorithm(conflict_sets):
    """
    Algorithm that handles the entire process from conflict sets to hitting sets

    :param conflict_sets: list of conflict sets as list
    :return: the hitting sets and minimal hitting sets as list of lists
    """
    # use issubset() to check if it is a subset of another set.
    
    hitting_sets = set()

    stack = ...
    while not stack:
        node = stack.pop()
        path = path_of(node)
        unhit = ...
        if not unhit:
            label = True
            hitting_sets.add(path)
        else:
            S = ...
            node.label = ...
            for child in node.children():
                Node(..., node, node.label, ...)

    minimal_hitting_sets = set()

    return None, None


class Node: # Node class
    def __init__(self, edge=None, parent=None):
        self.edge = edge # Line from parent node or their gate (X1, X2, O1, A2.. etc)
        self.parent = parent # Parent node
        self.label = None # The conflict set it is branching on, or has not hit yet
        self.children = [] # The children nodes

def path_of(node): # A way to get the path from node back to the root
    path = set()
    while node.parent is not None: # Just loop over all parent nodes and add their edges (gates) to a set
        path.add(node.edge)
        node = node.parent
    return path