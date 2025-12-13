class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right
        
# Excercise 3
# Height
def height(node):
    if node is None:
        return 
    else:
        left_height = height(node.left)
        right_height = height(node.right)
        return max(left_height, right_height) + 1

# T(n) = T(n-1)+ O(1)
# Time Complexity: O(n)
# Best Case Space Complexity: O(log(n))
# Worst Case Space Complexity: O(n)

# Excercise 4
# Pre-order Traversal
def pre_order(node):
    if node is not None:
        print(node.value, end=' ')
        pre_order(node.left)
        pre_order(node.right)

# T(n) = T(n-1)+ O(1)
# Time Complexity: O(n)
# Best Case Space Complexity: O(log(n))
# Worst Case Space Complexity: O(n)

# In-order Traversal
def in_order(node):
    if node is not None:
        in_order(node.left)
        print(node.value, end=' ')
        in_order(node.right)
# T(n) = T(n-1)+ O(1)
# Time Complexity: O(n)
# Best Case Space Complexity: O(log(n))
# Worst Case Space Complexity: O(n)


# Post-order Traversal
def post_order(node):
    if node is not None:
        post_order(node.left)
        post_order(node.right)
        print(node.value, end=' ')
# T(n) = T(n-1)+ O(1)
# Time Complexity: O(n)
# Best Case Space Complexity: O(log(n))
# Worst Case Space Complexity: O(n)
  
# Example nodes
Node4 = TreeNode(4)
Node5 = TreeNode(5)
Node2 = TreeNode(2, Node4, Node5)
Node3 = TreeNode(3)
Root = TreeNode(1, Node2, Node3)

print("Pre-order Traversal:")
pre_order(Root)  
print("\nIn-order Traversal:")
in_order(Root)   

print("\nPost-order Traversal:")
post_order(Root)  
