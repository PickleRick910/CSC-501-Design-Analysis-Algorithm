import random
import time
import matplotlib.pyplot as plt

class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

def build_tree(inorder, postorder):
    if not inorder or not postorder:
        return None

    if sorted(inorder) != sorted(postorder):
        return None  # Invalid input

    def helper(in_left, in_right):
        if in_left > in_right:
            return None

        # The root is the last element in the postorder list
        root_val = postorder.pop()
        root = TreeNode(root_val)

        # Find the index of the root in the inorder list
        index = idx_map[root_val]

        # Recursively build the right and left subtrees
        root.right = helper(index + 1, in_right)
        root.left = helper(in_left, index - 1)

        return root

    # Create a hashmap to find index of elements in inorder list
    idx_map = {val: idx for idx, val in enumerate(inorder)}
    return helper(0, len(inorder) - 1)

def inorder_traversal(node):
    return inorder_traversal(node.left) + [node.val] + inorder_traversal(node.right) if node else []

def postorder_traversal(node):
    return postorder_traversal(node.left) + postorder_traversal(node.right) + [node.val] if node else []

def generate_random_tree(n):
    def generate_node(val):
        return TreeNode(val)

    values = list(range(n))
    random.shuffle(values)
    
    def insert(root, val):
        if root is None:
            return generate_node(val)
        if val < root.val:
            root.left = insert(root.left, val)
        else:
            root.right = insert(root.right, val)
        return root

    root = None
    for val in values:
        root = insert(root, val)

    inorder_result = inorder_traversal(root)
    postorder_result = postorder_traversal(root)
    return inorder_result, postorder_result

def run_tests():
    test_cases = [
        ([], []),  # Empty tree
        ([1, 2, 3], [1, 3, 2]),  # No solution
        ([9, 3, 15, 20, 7], [9, 15, 7, 20, 3]),  # Small tree
    ]

    # Generate larger test cases
    inorder_20, postorder_20 = generate_random_tree(20)
    inorder_50, postorder_50 = generate_random_tree(50)
    inorder_100, postorder_100 = generate_random_tree(100)
    inorder_200, postorder_200 = generate_random_tree(200)

    large_test_cases = [
        (inorder_20, postorder_20),
        (inorder_50, postorder_50),
        (inorder_100, postorder_100),
        (inorder_200, postorder_200),
    ]

    test_cases.extend(large_test_cases)

    results = []

    for i, (inorder, postorder) in enumerate(test_cases):
        print(f"Test case {i + 1}:")
        start_time = time.time()
        root = build_tree(inorder, postorder)
        end_time = time.time()
        elapsed_time = end_time - start_time
        if root:
            print("Inorder traversal:", inorder_traversal(root))
            print("Postorder traversal:", postorder_traversal(root))
        else:
            print("No valid tree can be constructed.")
        print(f"Elapsed time: {elapsed_time:.6f} seconds")
        results.append((len(inorder), elapsed_time))
        print()
    
    return results

# Run the tests and capture results
results = run_tests()

# Displaying the results
sizes = [r[0] for r in results]
times = [r[1] for r in results]

plt.plot(sizes, times, marker='o')
plt.xlabel('Input size (n)')
plt.ylabel('Time (seconds)')
plt.title('Time Efficiency Analysis')
plt.grid(True)
plt.show()
