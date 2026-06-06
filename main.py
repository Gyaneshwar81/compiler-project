import sys
from parser import Parser
from optimizer import Optimizer
from codegen import Codegen

def parse_text(text):
    parser = Parser(text)
    return parser.parse()

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py \"<expression or statements separated by ';'>\"")
        print("Example: python main.py \"x = 2 ^ 3; y = x + 5; y * 2\"")
        return

    expr = sys.argv[1]
    codegen = Codegen()
    optimizer = Optimizer()

    try:
        # Split multiple statements by ';'
        statements = [stmt.strip() for stmt in expr.split(';') if stmt.strip()]
        last_result = None

        for stmt_text in statements:
            tree = parse_text(stmt_text)
            optimized_tree = optimizer.optimize(tree)
            last_result = codegen.eval(optimized_tree)

        # Print only the final result
        if last_result is not None:
            print(last_result)

    except ZeroDivisionError as e:
        print(f"Error: {e}")

    except NameError as e:
        print(f"Error: {e}")

    except SyntaxError as e:
        print(f"Syntax Error: {e}")

    except Exception as e:
        print(f"Unexpected Error: {e}")

if __name__ == "__main__":
    main()
