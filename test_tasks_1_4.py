"""Edge-case tests for Tasks 1 and 4: python test_tasks_1_4.py"""
from p3_env import *
from starter import *

EXAMPLE = build_tree(read_files("data/example.txt"))


def test_print_example():
    out = capture_output(print_tree, EXAMPLE)
    assert out.splitlines()[:3] == ["Root/", "  Folder1/", "    File1.txt (10 KB)"]


def test_file_directly_in_root():
    root = build_tree([("Root/top.txt", 7), ("Root/A/b.txt", 3)])
    assert root.children["top.txt"].is_file and root.children["top.txt"].parent is root
    assert capture_output(print_tree, root).splitlines() == ["Root/", "  A/", "    b.txt (3 KB)", "  top.txt (7 KB)"]
    assert largest_files(root, 1) == [(7, "Root/top.txt")]


def test_k_zero():
    assert largest_files(EXAMPLE, 0) == []
    assert largest_files(EXAMPLE, -1) == []


def test_k_larger_than_files():
    got = largest_files(EXAMPLE, 100)
    assert [s for s, p in got] == [30, 20, 15, 10, 5]


def test_duplicate_sizes():
    root = build_tree([("Root/a.txt", 5), ("Root/b.txt", 5), ("Root/c.txt", 5), ("Root/d.txt", 1)])
    got = largest_files(root, 2)
    assert [s for s, p in got] == [5, 5] and len({p for s, p in got}) == 2


def test_subfolder():
    folder = get_node(EXAMPLE, "Root/Folder1")
    assert largest_files(folder, 2) == [(20, "Root/Folder1/SubFolder1/File3.txt"), (10, "Root/Folder1/File1.txt")]


def test_empty_heap():
    h = MinHeap()
    assert len(h) == 0
    try:
        h.pop()
        assert False, "pop on an empty heap should raise IndexError"
    except IndexError:
        pass


def test_heap_sorts():
    h = MinHeap()
    for x in [5, 3, 8, 3, 1, 9, 0]:
        h.push(x)
    assert [h.pop() for _ in range(len(h))] == [0, 1, 3, 3, 5, 8, 9]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            check(name, fn)
