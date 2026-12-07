
import ast
import operator

variables = {}

OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod
}

def evaluate(node):
    if isinstance(node, ast.Constant):
        return node.value

    if isinstance(node, ast.Name):
        if node.id not in variables:
            raise ValueError(f"Unknown variable: {node.id}")
        return variables[node.id]

    if isinstance(node, ast.BinOp):
        op = OPS.get(type(node.op))
        if op is None:
            raise ValueError("Unsupported operation")
        return op(evaluate(node.left), evaluate(node.right))

    raise ValueError("Invalid expression")

def run(code):
    for number, line in enumerate(code.splitlines(), 1):
        line = line.strip()

        if not line or line.startswith("//"):
            continue

        try:
            if line.startswith("let "):
                name, expression = line[4:].split("=", 1)
                name = name.strip()

                if not name.isidentifier():
                    raise ValueError("Invalid variable name")

                variables[name] = evaluate(
                    ast.parse(expression.strip(), mode="eval").body
                )

            elif line.startswith("print(") and line.endswith(")"):
                expression = line[6:-1]
                result = evaluate(
                    ast.parse(expression, mode="eval").body
                )
                print(result)

            else:
                raise ValueError("Unknown command")

        except Exception as error:
            print(f"Line {number}: ERROR: {error}")

if __name__ == "__main__":
    print("AnitCode+ Interpreter v0.1")
    print("Interpreter ready!")
