"""Edge-case tests for Tasks 2 and 3: python test_tasks_2_3.py"""
from p3_env import *
from starter import *


def fresh_example():
    """A new example tree with sizes and index (updates change the tree, so each test gets its own)."""
    root = build_tree(read_files("data/example.txt"))
    compute_sizes(root)
    return root, build_index(root)


def folder_sizes(root):
    return {full_path(x): x.size for x in walk_tree(root) if not x.is_file}


def raises(error, fn, *args):
    try:
        fn(*args)
    except error:
        return True
    return False


def test_repeated_names():
    root = build_tree([("Root/b/top.txt", 1), ("Root/top.txt", 2), ("Root/a/top.txt", 3)])
    want = ["Root/a/top.txt", "Root/b/top.txt", "Root/top.txt"]
    assert find_dfs(root, "top.txt") == want and find_indexed(build_index(root), "top.txt") == want


def test_not_found():
    root, index = fresh_example()
    for name in ["nope.txt", "SubFolder1"]:          # folders are never results
        assert find_dfs(root, name) == [] and find_indexed(index, name) == []


def test_deep_tree():
    files = generate_files(3000, seed=42, max_depth=20)   # the checkers only go to depth 8
    root = build_tree(files)
    index = build_index(root)
    for name in random_queries(files, 200, seed=42):
        assert find_dfs(root, name) == find_indexed(index, name), f"DFS and index disagree on {name}"


def test_add_new_folders():
    root, index = fresh_example()
    add_file(root, index, "Root/New/Deep/x.txt", 9)
    new, deep = get_node(root, "Root/New"), get_node(root, "Root/New/Deep")
    assert new.parent is root and deep.parent is new and not deep.is_file
    assert new.size == 9 and deep.size == 9 and root.size == 89
    assert find_indexed(index, "x.txt") == ["Root/New/Deep/x.txt"]


def test_delete_last_copy():
    root, index = fresh_example()
    delete_file(root, index, "Root/Folder2/SubFolder1/SubFolder2/File4.txt")
    assert "File4.txt" not in index
    assert get_node(root, "Root/Folder2/SubFolder1/SubFolder2").size == 0   # empty folder stays
    assert get_node(root, "Root/Folder2").size == 30 and root.size == 65


def test_add_replaces():
    root, index = fresh_example()
    add_file(root, index, "Root/Folder1/File1.txt", 50)
    assert get_node(root, "Root/Folder1").size == 75 and root.size == 120
    assert find_indexed(index, "File1.txt") == ["Root/Folder1/File1.txt"]


def test_bad_updates():
    root, index = fresh_example()
    before = folder_sizes(root)
    for bad in ["Root/Folder1/File1.txt/x.txt", "Other/a.txt", "Root/Folder1"]:
        assert raises(ValueError, add_file, root, index, bad, 5), f"adding {bad} should raise ValueError"
    for bad in ["Root/Folder1/nope.txt", "Root/Folder1"]:
        assert raises(FileNotFoundError, delete_file, root, index, bad), f"deleting {bad} should raise FileNotFoundError"
    assert folder_sizes(root) == before


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            check(name, fn)
