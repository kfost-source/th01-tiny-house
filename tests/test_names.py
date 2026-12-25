# SPDX-License-Identifier: GPL-3.0-or-later
"""Python keeps one module for each name. When two tests load two different files with the same name, the second test silently gets the first file.
This check follows every import of every test, reads only the text, and fails when one name leads to two files."""
import ast, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent


def folders(text, root):
    """Folders that a file adds to sys.path, from lines such as  sys.path.insert(0, str(ROOT / "sim" / "towing"))"""
    found = (re.sub(r'[\s"/]*/\s*"|"\s*', "/", m).strip("/") for line in text.splitlines() if "sys.path" in line for m in re.findall(r'(?:/\s*"[^"]+"\s*)+', line))
    return [root / f for f in found if (root / f).is_dir()]


def loaded(root):
    """{module name: {file: the test that leads to it}}"""
    names = {}
    for test in sorted((root / "tests").glob("test_*.py")):
        todo, seen = [(test, [])], set()
        while todo:
            f, path = todo.pop(); text = f.read_text(encoding="utf-8"); path = folders(text, root) + path + [f.parent]
            for n in ast.walk(ast.parse(text)):
                wanted = [a.name for a in n.names] if isinstance(n, ast.Import) else [n.module] if isinstance(n, ast.ImportFrom) and n.module and not n.level else []
                for name in wanted:
                    hit = next((d / f"{name.split('.')[0]}.py" for d in path if (d / f"{name.split('.')[0]}.py").exists()), None)
                    if hit: names.setdefault(hit.stem, {}).setdefault(hit.resolve(), test.name)
                    if hit and hit not in seen: seen.add(hit); todo.append((hit, path))
    return names


def clashes(root):
    return {n: {str(f.relative_to(root.resolve())): t for f, t in files.items()} for n, files in loaded(root).items() if len(files) > 1}


def test_no_two_files_share_a_name():
    assert not (c := clashes(ROOT)), f"rename one file, or load it with importlib under its own name: {c}"


def test_the_check_sees_the_real_imports():
    n = loaded(ROOT); assert {"size", "house", "check_params", "garden_year", "spec"} <= set(n), sorted(n)


def test_a_planted_clash_is_caught(tmp_path):
    for f, t in {"tests/test_a.py": 'import sys\nsys.path.insert(0, str(ROOT / "one"))\nimport size\n', "tests/test_b.py": 'import sys\nsys.path[:0] = [str(ROOT / "x"), str(ROOT / "two" / "deep")]\nimport helper\n',
                 "one/size.py": "", "two/deep/helper.py": "def f():\n    import size\n", "two/deep/size.py": "", "x/y.py": ""}.items():
        (tmp_path / f).parent.mkdir(parents=True, exist_ok=True); (tmp_path / f).write_text(t)
    assert set(clashes(tmp_path)) == {"size"} and len(clashes(tmp_path)["size"]) == 2
