""" Data Structures – Assignment (Unit 4)

Trees & Graphs Solution

Course: Basics of Data Structures (ETCCBD201)


---

1. Python Program (dmmt_toolkit.py)"""

# dmmt_toolkit.py

# -----------------------------
# Binary Search Tree Classes
# -----------------------------

class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert Function
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return BSTNode(key)

        if key < node.key:
            node.left = self._insert(node.left, key)
        else:
            node.right = self._insert(node.right, key)

        return node

    # Search Function
    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None:
            return False

        if node.key == key:
            return True

        if key < node.key:
            return self._search(node.left, key)
        else:
            return self._search(node.right, key)

    # Inorder Traversal
    def inorder_traversal(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.key)
            self._inorder(node.right, result)

    # Delete Function
    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return node

        # Find node to delete
        if key < node.key:
            node.left = self._delete(node.left, key)

        elif key > node.key:
            node.right = self._delete(node.right, key)

        else:
            # Case 1: No child
            if node.left is None and node.right is None:
                return None

            # Case 2: One child
            elif node.left is None:
                return node.right

            elif node.right is None:
                return node.left

            # Case 3: Two children
            temp = self._min_value_node(node.right)
            node.key = temp.key
            node.right = self._delete(node.right, temp.key)

        return node

    # Find minimum value node
    def _min_value_node(self, node):
        current = node

        while current.left is not None:
            current = current.left

        return current


# -----------------------------
# Graph Class
# -----------------------------

class Graph:
    def __init__(self):
        self.graph = {}

    # Add Edge
    def add_edge(self, u, v, weight):
        if u not in self.graph:
            self.graph[u] = []

        self.graph[u].append((v, weight))

        # Ensure destination node exists
        if v not in self.graph:
            self.graph[v] = []

    # Print Graph
    def print_graph(self):
        print("Adjacency List:")

        for node in self.graph:
            print(f"{node} -> {self.graph[node]}")

    # BFS Traversal
    def bfs(self, start):
        visited = set()
        queue = [start]
        visited.add(start)

        print("\nBFS Traversal:")

        while queue:
            current = queue.pop(0)
            print(current, end=" ")

            for neighbor, weight in self.graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        print()

    # DFS Traversal
    def dfs(self, start):
        visited = set()

        print("\nDFS Traversal:")
        self._dfs_recursive(start, visited)
        print()

    def _dfs_recursive(self, node, visited):
        visited.add(node)
        print(node, end=" ")

        for neighbor, weight in self.graph[node]:
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited)


# -----------------------------
# Main Program
# -----------------------------

if __name__ == "__main__":

    print("==============================")
    print("BINARY SEARCH TREE OPERATIONS")
    print("==============================")

    bst = BST()

    # Insert values
    values = [50, 30, 70, 20, 40, 60, 80]

    print("\nInserting values:")
    for value in values:
        bst.insert(value)
        print(value, end=" ")

    print("\n\nInorder Traversal:")
    print(bst.inorder_traversal())

    # Search operations
    print("\nSearch Operations:")
    print("Search 20:", bst.search(20))
    print("Search 90:", bst.search(90))

    # Delete leaf node
    print("\nDelete leaf node (20):")
    bst.delete(20)
    print("Inorder Traversal:")
    print(bst.inorder_traversal())

    # Create one-child case
    bst.insert(65)

    print("\nInserted 65 to create one-child case")
    print("Inorder Traversal:")
    print(bst.inorder_traversal())

    # Delete node with one child
    print("\nDelete node with one child (60):")
    bst.delete(60)
    print("Inorder Traversal:")
    print(bst.inorder_traversal())

    # Delete node with two children
    print("\nDelete node with two children (30):")
    bst.delete(30)
    print("Inorder Traversal:")
    print(bst.inorder_traversal())

    print("\n==============================")
    print("GRAPH OPERATIONS")
    print("==============================")

    g = Graph()

    # Add edges
    g.add_edge('A', 'B', 2)
    g.add_edge('A', 'C', 4)
    g.add_edge('B', 'D', 7)
    g.add_edge('B', 'E', 3)
    g.add_edge('C', 'E', 1)
    g.add_edge('D', 'F', 5)
    g.add_edge('E', 'D', 2)
    g.add_edge('E', 'F', 6)
    g.add_edge('C', 'F', 8)

    # Print graph
    g.print_graph()

    # BFS and DFS
    g.bfs('A')
    g.dfs('A')

"""---

2. Expected Output (output.txt)

==============================
BINARY SEARCH TREE OPERATIONS
==============================

Inserting values:
50 30 70 20 40 60 80

Inorder Traversal:
[20, 30, 40, 50, 60, 70, 80]

Search Operations:
Search 20: True
Search 90: False

Delete leaf node (20):
Inorder Traversal:
[30, 40, 50, 60, 70, 80]

Inserted 65 to create one-child case
Inorder Traversal:
[30, 40, 50, 60, 65, 70, 80]

Delete node with one child (60):
Inorder Traversal:
[30, 40, 50, 65, 70, 80]

Delete node with two children (30):
Inorder Traversal:
[40, 50, 65, 70, 80]

==============================
GRAPH OPERATIONS
==============================

Adjacency List:
A -> [('B', 2), ('C', 4)]
B -> [('D', 7), ('E', 3)]
C -> [('E', 1), ('F', 8)]
D -> [('F', 5)]
E -> [('D', 2), ('F', 6)]
F -> []

BFS Traversal:
A B C D E F

DFS Traversal:
A B D F E C


---

3. Short Report Content (report.pdf)

Binary Search Tree (BST)

Why inorder traversal prints BST in sorted order

In a Binary Search Tree, all values smaller than the root are stored in the left subtree and all values greater than the root are stored in the right subtree. Inorder traversal visits:

1. Left subtree


2. Root node


3. Right subtree



Because of this order, elements are printed in ascending sorted order.

Time Complexity of BST

Operation	Average Case	Worst Case

Insert	O(log n)	O(n)
Search	O(log n)	O(n)
Delete	O(log n)	O(n)


Average complexity is O(log n) because the tree remains balanced most of the time. Worst case becomes O(n) when the tree becomes skewed like a linked list.


---

Graph Traversal

Difference between BFS and DFS

BFS	DFS

BFS explores level by level	DFS explores deeply first
Uses queue	Uses stack or recursion
Finds shortest path in unweighted graph	Useful for cycle detection
More memory usage	Less memory in some cases


Real-World Applications

BFS

BFS is used in shortest path finding in unweighted networks such as social media friend connections and maps.

DFS

DFS is used in cycle detection, maze solving, and topological sorting.


---

4. Observations

1. BST allows fast searching, insertion, and deletion.


2. Inorder traversal of BST always produces sorted data.


3. BFS visits nodes level by level.


4. DFS explores one branch completely before backtracking.


5. Adjacency list representation saves memory for sparse graphs.




---

5. References

1. Python Official Documentation – https://docs.python.org/3/


2. GeeksforGeeks – Binary Search Tree and Graph Traversal Concepts"""