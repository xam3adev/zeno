import sys
from Lexer import tokenize
from Parser import parse
from Interpreter import interpret


VERSION = "1.0"


def print_help():
    print("""
Zeno Programming Language
Version 1.0

Usage:
    zeno <file.zn>
    zeno run <file.zn>

Commands:
    run       Run a Zeno program
    version   Show Zeno version
    help      Show this help message
""")


def print_version():
    print(f"Zeno {VERSION}")


def run_file(filename):

    if not filename.endswith(".zn"):
        print("Error: Zeno files must use the .zn extension.")
        return 1

    try:

        with open(filename, "r", encoding="utf-8") as file:
            source = file.read()

        tokens = tokenize(source)

        ast = parse(tokens)

        interpret(ast)

        return 0

    except FileNotFoundError:

        print(f"Error: file '{filename}' was not found.")

        return 1

    except SyntaxError as error:

        print(f"Syntax Error: {error}")

        return 1

    except NameError as error:

        print(f"Name Error: {error}")

        return 1

    except RuntimeError as error:

        print(f"Runtime Error: {error}")

        return 1

    except Exception as error:

        print(f"Internal Error: {error}")

        return 1


def main():

    arguments = sys.argv[1:]

    if not arguments:

        print_help()
        return 0

    command = arguments[0]

    if command == "help":
        print_help()
        return 0

    if command == "version":
        print_version()
        return 0

    if command == "run":

        if len(arguments) < 2:

            print("Error: missing Zeno file.")
            print("Usage: zeno run <file.zn>")

            return 1

        return run_file(arguments[1])

    # Allow:
    #
    # zeno main.zn

    if command.endswith(".zn"):

        return run_file(command)

    print(f"Unknown command: {command}")
    print("Use 'zeno help' for help.")

    return 1


if __name__ == "__main__":
    sys.exit(main())