"""AST-based Python code metrics for ColdShield AI."""
import ast
import io
import tokenize
from pathlib import Path

FEATURES = [
    "functions", "classes", "if_statements", "loops", "loc",
    "comment_lines", "comment_ratio", "cyclomatic_complexity",
    "max_nesting_depth",
]


def _comment_line_numbers(source: str) -> set[int]:
    """Return line numbers containing Python comment tokens."""
    result = set()
    try:
        for token in tokenize.generate_tokens(io.StringIO(source).readline):
            if token.type == tokenize.COMMENT:
                result.add(token.start[0])
    except (tokenize.TokenError, IndentationError):
        pass
    return result


def analyze_source(source: str) -> dict:
    """Parse source and return the nine training/prediction features."""
    tree = ast.parse(source)
    lines = source.splitlines()
    comment_lines = _comment_line_numbers(source)
    loc = sum(1 for n, line in enumerate(lines, 1)
              if line.strip() and n not in comment_lines)

    functions = sum(isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
                    for n in ast.walk(tree))
    classes = sum(isinstance(n, ast.ClassDef) for n in ast.walk(tree))
    if_statements = sum(isinstance(n, ast.If) for n in ast.walk(tree))
    loops = sum(isinstance(n, (ast.For, ast.While, ast.AsyncFor))
                for n in ast.walk(tree))

    decisions = 0
    for node in ast.walk(tree):
        if isinstance(node, (ast.If, ast.For, ast.While, ast.AsyncFor,
                             ast.ExceptHandler, ast.IfExp)):
            decisions += 1
        elif isinstance(node, ast.BoolOp):
            decisions += max(0, len(node.values) - 1)
    cyclomatic = decisions + 1

    nesting_nodes = (ast.If, ast.For, ast.While, ast.AsyncFor, ast.Try)
    max_depth = 0

    def walk_depth(node, depth=0):
        nonlocal max_depth
        max_depth = max(max_depth, depth)
        for child in ast.iter_child_nodes(node):
            next_depth = depth + 1 if isinstance(child, nesting_nodes) else depth
            walk_depth(child, next_depth)

    walk_depth(tree)
    ratio = (len(comment_lines) / loc * 100) if loc else 0.0
    return {
        "functions": int(functions),
        "classes": int(classes),
        "if_statements": int(if_statements),
        "loops": int(loops),
        "loc": int(loc),
        "comment_lines": int(len(comment_lines)),
        "comment_ratio": round(ratio, 2),
        "cyclomatic_complexity": int(cyclomatic),
        "max_nesting_depth": int(max_depth),
    }


def analyze_file(file_path) -> dict:
    path = Path(file_path)
    return analyze_source(path.read_text(encoding="utf-8", errors="replace"))
