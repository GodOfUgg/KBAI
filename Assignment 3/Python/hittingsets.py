import random # for heuristic 4
from time import perf_counter # for measurement of heuristics

def run_hitting_set_algorithm(conflict_sets, heuristic="first"):
    """
    Algorithm that handles the entire process from conflict sets to hitting sets

    :param conflict_sets: list of conflict sets as list
    :param heuristic: heuristic for function which are "first", "min", "max", "random"
    :return: the hitting sets and minimal hitting sets as list of lists as well as number of nodes created and runtime
    """
    start = perf_counter() # Runtime for the whole function
    hitting_sets = set()

    stack = [Node()] # the stack we use to loop over all nodes
    number_of_nodes = 1 # Counting the number of nodes created, start at one for root
    while stack:
        node = stack.pop()
        path = path_of(node)
        unhit = [conflict_set for conflict_set in conflict_sets if path.isdisjoint(conflict_set)] # We check if our current path covers every conflict set and add the conflict sets we have not hit yet in our path
        if not unhit:
            node.label = True # If all conflict sets have been hit we add the path to hitting_sets and set its label to true
            hitting_sets.add(frozenset(path))
        else: # If there are unhit conflict sets left we can choose the next conflict set to hit based on different heuristics
            if heuristic == "first":
                chosen_conflict_set = unhit[0] # Simple heuristic; simply hit the first conflict set
            elif heuristic == "min":
                chosen_conflict_set = min(unhit, key=len) # Heuristic that chooses the smallest conflict set
            elif heuristic == "max":
                chosen_conflict_set = max(unhit, key=len) # Heuristic that chooses the largest conflict set
            elif heuristic == "random":
                chosen_conflict_set = random.choice(unhit) # heuristic that chooses a random conflict set
            else:
                raise ValueError(f"Unknown heuristic: {heuristic}")
            node.label = chosen_conflict_set # The new label is the conflict set we chose
            for gate in chosen_conflict_set:
                child_node = Node(gate, node) # For each gate in the conflict set we create a node for it 
                number_of_nodes += 1
                node.children.append(child_node) # We add them as children for the current node and loop over these new nodes by adding them to the stack
                stack.append(child_node)

    minimal_hitting_sets = set()

    for current_set in hitting_sets: # To get the minimal hitting sets we simply check for each hitting set if there exist no smaller subsets in hitting_sets 
        found_smaller = False

        for other_set in hitting_sets:
            if other_set.issubset(current_set) and other_set < current_set:
                found_smaller = True

        if found_smaller is False:
            minimal_hitting_sets.add(current_set) # If there exist no smaller subsets in hitting_sets of our current hitting set we add the set to minimal_hitting_sets

    hitting_sets = [list(hitting_set) for hitting_set in hitting_sets] # We want lists of lists so we convert the frozensets of sets into lists of lists
    minimal_hitting_sets = [list(hitting_set) for hitting_set in minimal_hitting_sets]

    end = perf_counter()
    runtime_seconds = end-start
    return hitting_sets, minimal_hitting_sets, number_of_nodes, runtime_seconds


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