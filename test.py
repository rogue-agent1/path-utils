from path_utils import normalize, split_all, ext, stem, find, common_prefix
import os
assert ext("test.py") == ".py"
assert stem("test.py") == "test"
parts = split_all("/usr/local/bin")
assert "usr" in parts
results = find(".", "*.py", max_depth=1)
assert isinstance(results, list)
cp = common_prefix("/usr/local/bin", "/usr/local/lib")
assert "local" in cp
print("Path utils tests passed")