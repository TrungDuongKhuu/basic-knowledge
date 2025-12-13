class bNode(object):
    def __init__(self, data=None):
        self.left = None
        self.right = None
        self.data = data

    def print_levels(self):
        max_depth = self._get_max_depth(self)
        for level in range(max_depth + 1):
            print("Level", level + 1, end=": ")
            self._print_given_level(self, level)
            print()

    def _get_max_depth(self, node):
        if node is None:
            return -1
        else:
            left_depth = self._get_max_depth(node.left)
            right_depth = self._get_max_depth(node.right)
            return max(left_depth, right_depth) + 1

    def _print_given_level(self, node, level):
        if node is None:
            if level == 0:
                print("None", end=" ")
            else:
                self._print_given_level(None, level - 1)
                self._print_given_level(None, level - 1)
        elif level == 0:
            print(node.data, end=" ")
        elif level > 0:
            self._print_given_level(node.left, level - 1)
            self._print_given_level(node.right, level - 1)
        else:
            return

class LinkedList:
    def __init__(self, data=None):
        self.data = data
        self.left = None
        self.right = None

    def print_levels(self):
        if self is None:
            return
        queue = []
        queue.append(self)
        while len(queue) > 0:
            level_size = len(queue)
            for i in range(level_size):
                current = queue.pop(0)
                print(current.data, end=" ")
                if current.left:
                    queue.append(current.left)
                if current.right:
                    queue.append(current.right)
            print()

    def NLR(self):
        print("Pre-order traversal:")
        self._NLR_recursive(self)

    def _NLR_recursive(self, node):
        if node is not None:
            print(node.data, end=" ")
            self._NLR_recursive(node.left)
            self._NLR_recursive(node.right)

    def LNR(self):
        print("\nIn-order traversal:")
        self._LNR_recursive(self)

    def _LNR_recursive(self, node):
        if node is not None:
            self._LNR_recursive(node.left)
            print(node.data, end=" ")
            self._LNR_recursive(node.right)

    def LRN(self):
        print("\nPost-order traversal:")
        self._LRN_recursive(self)

    def _LRN_recursive(self, node):
        if node is not None:
            self._LRN_recursive(node.left)
            self._LRN_recursive(node.right)
            print(node.data, end=" ")

    def breadthFirstSearch(self, target):
        if self is None:
            return None
        queue = [(self, [])]  # Queue stores (node, path) pairs
        while queue:
            current, path = queue.pop(0)
            if current.data == target:
                return path + [current.data]
            if current.left:
                queue.append((current.left, path + [current.data]))
            if current.right:
                queue.append((current.right, path + [current.data]))
        return None

    def depthFirstSearch(self, target):
        if self is None:
            return None
        stack = [(self, [])]  # Stack stores (node, path) pairs
        while stack:
            current, path = stack.pop()
            if current.data == target:
                return path + [current.data]
            if current.right:
                stack.append((current.right, path + [current.data]))
            if current.left:
                stack.append((current.left, path + [current.data]))
        return None

    def breadthFirstSearchV(self, data):
        if self is None:
            return None
        queue = [(self, [])]
        
        while queue:
            current, path = queue.pop(0)
            if current.data == data:
                return path + [current.data]
            
            if current.left:
                queue.append((current.left, path + [current.data]))
            
            if current.right:
                queue.append((current.right, path + [current.data]))
        
        return None
#Example
A = bNode('A')
A.left = bNode('B')
A.right = bNode('C')
B = A.left
C = A.right
B.right = bNode('D')
D = B.right
C.left = bNode('E')
C.right = bNode('F')
E = C.left
F = C.right
D.left = bNode('G')
D.right = bNode('H')
E.left = bNode('I')
G = D.left
H = D.right
I = E.left
H.left = bNode('J')
J = H.left
I.left = bNode('K')
I.right = bNode('L')
K = I.left
L = I.right

# Print the tree in the desired format
print("Levels:")
A.print_levels()

#Ex 1
print("Ex 1: ")
root_node = bNode('2')
root_node.left = bNode('7')
root_node.right = bNode('5')
left_node = root_node.left
right_node = root_node.right
left_node.left = bNode('2')
left_node.right = bNode('6')
right_node.right = bNode('9')
right_left = left_node.right
right_left.left = bNode('5')
right_left.right = bNode('11')
right_right = right_node.right
right_right.left = bNode('4')

print("Levels:")
root_node.print_levels()

Node_50 = bNode('50')
Node_50.left = bNode('17')
Node_50.right = bNode('76')
Node_17 = Node_50.left
Node_76 = Node_50.right
Node_17.left = bNode('9')
Node_17.right = bNode('23')
Node_76.left = bNode('54')
Node_9 = Node_17.left
Node_23 = Node_17.right
Node_9.right = bNode('14')
Node_23.left = bNode('19')
Node_54 = Node_76.left
Node_54.right = bNode('72')
Node_14 = Node_9.right
Node_14.left = bNode('12')
Node_12 = Node_14.left
Node_72 = Node_54.right
Node_72.left = bNode('67')
Node_67 = Node_72.left

print("Levels:")
Node_50.print_levels()

# First binary tree
root_node_1 = LinkedList('2')
root_node_1.left = LinkedList('7')
root_node_1.right = LinkedList('5')
root_node_1.left.left = LinkedList('2')
root_node_1.left.right = LinkedList('6')
root_node_1.right.right = LinkedList('9')
root_node_1.left.right.left = LinkedList('5')
root_node_1.left.right.right = LinkedList('11')
root_node_1.right.right.left = LinkedList('4')

# Second binary tree
root_node_2 = LinkedList('50')
root_node_2.left = LinkedList('17')
root_node_2.right = LinkedList('76')
root_node_2.left.left = LinkedList('9')
root_node_2.left.right = LinkedList('23')
root_node_2.right.left = LinkedList('54')
root_node_2.right.left.right = LinkedList('72')
root_node_2.left.left.right = LinkedList('14')
root_node_2.left.left.right.left = LinkedList('12')
root_node_2.left.right.right = LinkedList('19')
root_node_2.right.left.right.left = LinkedList('67')

#Ex 2
print("Ex 2: ")
print("Levels of the first binary tree:")
root_node_1.print_levels()
print("\nLevels of the second binary tree:")
root_node_2.print_levels()

#Ex 3
print("Ex 3: ")
root_node_1.NLR()
root_node_2.LNR()
root_node_1.LRN()
print()


#Ex 4:
print("Ex 4: ")
def find_and_print_path(root, data, search_function, method):
    print(f"Using {method} to find data {data}:")
    path = root.breadthFirstSearch(data) if search_function == "BFS" else root.depthFirstSearch(data)
    if path:
        print("Path:", " -> ".join(path))
    else:
        print(f"Data {data} not found in the tree.")
find_and_print_path(root_node_1, '11', "BFS", "breadth-first search")
find_and_print_path(root_node_1, '19', "DFS", "depth-first search")
find_and_print_path(root_node_2, '11', "BFS", "breadth-first search")
find_and_print_path(root_node_2, '19', "DFS", "depth-first search")

#Ex 5:
print("Ex 5: ")
def find_and_print_path_vector(node, data):
    print(f"Using breadth-first search to find data {data}:")
    path = node.breadthFirstSearchV(data)
    if path:
        print("Path:", " -> ".join(map(str, path)))
    else:
        print(f"Data {data} not found in the tree.")

# Example usage
find_and_print_path_vector(root_node_1, '11')
find_and_print_path_vector(root_node_2, '19')
