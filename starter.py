"""Project 3: Directory Tree: Search and Folder Sizes -- your code.

Fill in every TODO (replace `raise NotImplementedError()`). Keep the function names and
arguments so that run_checks.py can test them. Then run:
    python run_checks.py           # tests (handout example + random tests)
    python run_example.py          # full report for data/example.txt (or another input file)
    python run_experiment.py       # doubling experiment, CSV and plot in results/
"""

from p3_env import *


# ============================================================================
# Task 1 — Build and print the tree
# ============================================================================

def build_tree(files):
    """Build the tree from (path, size) pairs and return the root folder."""
    root = Node(files[0][0].split("/")[0])

    for path, size in files:
        parts = path.split("/")
        folder_names = parts[1:-1]   # skip root and file name at the end
        file_name = parts[-1]

        current = root

        # add folders
        for name in folder_names:
            if name not in current.children:
                current.children[name] = Node(name, parent=current)
            current = current.children[name]

        # add file
        current.children[file_name] = Node(file_name, parent=current, is_file=True, size=size)

    # Running time: d parts (d = depth) and n (n = number of files), so building the tree is O(n * d)
    return root


def print_tree(node, depth=0):
    """Print the tree below node (2 spaces per level, children sorted by name)."""
    indent = "  " * depth   # 2 spaces per level of depth

    if node.is_file:
        # Files are leaves: print the name and size, nothing below them.
        print(f"{indent}{node.name} ({node.size} KB)")
    else:
        # Folders get a trailing "/" and then we recurse into each child, one level deeper.
        print(f"{indent}{node.name}/")
        # sorted() just orders the names so the output is predictable.
        # (Sorting here is only for display, not part of an algorithm we're studying.)
        for child_name in sorted(node.children):
            print_tree(node.children[child_name], depth + 1)

    # Running time: every node is printed once, so it's O(n)


# ============================================================================
# Task 2 — Find a file by name: DFS and a hash index
# ============================================================================

def find_dfs(root, name):
    """All full paths of files called `name`, found by DFS; sorted."""
    found = []

    # DFS with our own stack (no recursion, so a deep tree can't hit Python's recursion limit)
    stack = [root]
    while stack:
        node = stack.pop()
        if node.is_file:
            if node.name == name:
                found.append(full_path(node))   # O(d) but only for r files that match
        else:
            stack.extend(node.children.values())

    # Running time: every node is pushed and popped once -> O(n) per query, plus O(r * d) for the r matching paths and O(r log r) to sort them
    return sorted(found)


def build_index(root):
    """Hash table: file name -> set of full paths. Built with one DFS."""
    index = {}

    # same DFS but each stack entry caries node path
    stack = [(root, root.name)]
    while stack:
        node, path = stack.pop()
        if node.is_file:
            if node.name not in index:
                index[node.name] = set()   
            index[node.name].add(path)
        else:
            for child_name, child in node.children.items():
                stack.append((child, path + "/" + child_name))

    # Running time: one DFS, O(1) expected per dict/set insert -> O(n) to build, done once
    return index


def find_indexed(index, name):
    """All full paths of files called `name`, from the index; sorted."""
    if name not in index:
        return []                   
    # Running time: one hash lookup, O(1) expected, plus O(r log r) to sort the r paths found
    return sorted(index[name])


# ============================================================================
# Task 3 — Folder sizes as a subtree property, and updates
# ============================================================================

def compute_sizes(node):
    """Set every folder's size to the total size inside it; return node's size. O(n)."""
    # TODO: a file just returns its size
    # TODO: a folder: size = sum of compute_sizes(child) over its children; store it in node.size and return it
    raise NotImplementedError()


def add_file(root, index, path, size):
    """Add a new file; update only its ancestors and the index."""
    # TODO: walk down the path from the root, creating missing folders (size 0)
    # TODO: create the file node and add path to the set index[name]
    # TODO: walk up the parent pointers from the file's folder to the root, adding size to every folder
    raise NotImplementedError()


def delete_file(root, index, path):
    """Delete a file; update only its ancestors and the index."""
    # TODO: find the file with get_node
    # TODO: remove it from its folder's children and its path from the index (delete the entry when the set becomes empty)
    # TODO: walk up from its folder to the root, subtracting its size
    raise NotImplementedError()


# ============================================================================
# Task 4 — The k largest files with your own min-heap
# ============================================================================

class MinHeap:
    """Binary min-heap stored in a list (Q[0] is the smallest item)."""

    def __init__(self):
        self.Q = []

    def __len__(self):
        return len(self.Q)

    def peek(self):
        """The smallest item (do not remove it)."""
        return self.Q[0]

    def push(self, item):
        self.Q.append(item)
        i = len(self.Q) - 1

        # swap up one level if new item smaller than its parent (O(log size))
        while i > 0:
            parent = (i - 1) // 2
            if self.Q[i] < self.Q[parent]:
                self.Q[i], self.Q[parent] = self.Q[parent], self.Q[i]
                i = parent
            else:
                break

    def pop(self):
        """Remove and return the smallest item."""
        if not self.Q:
            raise IndexError("pop from an empty heap")
        # last item to the root, then remove the old smallest from the end (end -> O(1), start -> O(n))
        last = len(self.Q) - 1
        self.Q[0], self.Q[last] = self.Q[last], self.Q[0]
        smallest = self.Q.pop()

        # item at the root is probably bigger than its children, swap until both children are bigger
        i = 0
        n = len(self.Q)
        while True:
            left = 2 * i + 1
            right = 2 * i + 2
            smaller = i
            if left < n and self.Q[left] < self.Q[smaller]:
                smaller = left
            if right < n and self.Q[right] < self.Q[smaller]:
                smaller = right
            if smaller == i:
                break
            self.Q[i], self.Q[smaller] = self.Q[smaller], self.Q[i]
            i = smaller

        return smallest


def largest_files(folder, k):
    """The k largest files under folder as (size, full path), largest first. O(m log k)."""
    if k <= 0:
        return []
    heap = MinHeap()

    # depth first search to make a stack of tuples: (node, its full path)
    # not full_path() since it goes up to the root for every file
    stack = [(folder, full_path(folder))]
    while stack:
        node, path = stack.pop()
        if node.is_file:
            item = (node.size, path) # tuples compare size -> then by path
            if len(heap) < k:
                heap.push(item)      # heap isn't full yet -> add
            elif item > heap.peek():
                heap.pop()           # bigger than the smallest of our top k:
                heap.push(item)      # replace it
        else:
            for name, child in node.children.items():
                stack.append((child, path + "/" + name))

    # reverse to get largest first.
    result = []
    while len(heap) > 0:
        result.append(heap.pop())
    result.reverse()

    # each m file does one pop + one push on heap of size <= k, so O(log k) each -> O(m log k) total
    return result


# ============================================================================
# Full report (provided)
# ============================================================================

def analyze(source, find=("File4.txt",), k=2):
    """Full report for a file list (or text): the tree, searches, folder sizes, an update, and the k largest files. Provided."""
    files = read_files(source)
    root = build_tree(files)
    if len(files) <= 30:
        print_tree(root)
    else:
        print(f"{len(files)} files (tree not printed)")
    index = build_index(root)
    for name in find:
        print(f"\nFind {name}:")
        print("  DFS:  ", find_dfs(root, name))
        print("  index:", find_indexed(index, name))
    compute_sizes(root)
    folders = [x for x in sorted(walk_tree(root), key=full_path) if not x.is_file]
    print("\nFolder sizes (KB):", ", ".join(f"{full_path(x)} {x.size}" for x in folders[:12]),
          "..." if len(folders) > 12 else "")
    print(f"\nThe {k} largest files under {root.name}:", largest_files(root, k))
    return root, index
