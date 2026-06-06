from parser import Parser
from optimizer import Optimizer
from codegen import Codegen

def parse_text(text):
    parser = Parser(text)
    return parser.parse()

def main():
    print("Math DSL REPL — supports + - * / ^, parentheses, assignments, and multiple statements (separated by ';')")
    print("Type Ctrl+C or Ctrl+D to exit.\n")

    codegen = Codegen()
    optimizer = Optimizer()

    while True:
        try:
            text = input("mathdsl> ").strip()
            if not text:
                continue

            # Split multiple statements by ';'
            statements = [stmt.strip() for stmt in text.split(';') if stmt.strip()]
            for stmt_text in statements:
                tree = parse_text(stmt_text)
                optimized_tree = optimizer.optimize(tree)
                result = codegen.eval(optimized_tree)

                # Only print result if the statement is an expression
                # For Program node, the last statement's value is printed
                if result is not None:
                    print(result)

        except KeyboardInterrupt:
            print("\nExiting Math DSL REPL.")
            break

        except EOFError:
            print("\nGoodbye!")
            break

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
