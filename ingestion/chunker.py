import ast

def chunk_python_code(code):
    chunks = []
    try:
        tree = ast.parse(code)
        lines = code.splitlines()
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                chunks.append(
                    "\n".join(lines[node.lineno-1:node.end_lineno])
                )
    except Exception:
        pass
    return chunks

def fallback_chunk(text, size=300, overlap=50):
    tokens = text.split()
    chunks = []
    for i in range(0, len(tokens), size - overlap):
        chunks.append(" ".join(tokens[i:i+size]))
    return chunks
