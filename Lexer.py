def tokenize(source):
    tokens = []
    word = ""
    string = ""
    number = ""
    in_string = False

    i = 0

    while i < len(source):

        char = source[i]

        if in_string:
            if char == '"':
                tokens.append(("STRING", string))
                string = ""
                in_string = False
            else:
                string += char

            i += 1
            continue

        if char == '"':
            if word:
                tokens.append(("WORD", word))
                word = ""

            if number:
                tokens.append(("NUMBER", number))
                number = ""

            in_string = True
            i += 1
            continue

        if char.isalpha():
            if number:
                tokens.append(("NUMBER", number))
                number = ""

            word += char
            i += 1
            continue

        if char.isdigit():
            if word:
                tokens.append(("WORD", word))
                word = ""

            number += char
            i += 1
            continue

        if word:
            tokens.append(("WORD", word))
            word = ""

        if number:
            tokens.append(("NUMBER", number))
            number = ""

        # Two-character operators

        if char == "=" and i + 1 < len(source) and source[i + 1] == "=":
            tokens.append(("EQUAL_EQUAL", "=="))
            i += 2
            continue

        if char == "!" and i + 1 < len(source) and source[i + 1] == "=":
            tokens.append(("NOT_EQUAL", "!="))
            i += 2
            continue

        if char == ">" and i + 1 < len(source) and source[i + 1] == "=":
            tokens.append(("GREATER_EQUAL", ">="))
            i += 2
            continue

        if char == "<" and i + 1 < len(source) and source[i + 1] == "=":
            tokens.append(("LESS_EQUAL", "<="))
            i += 2
            continue

        if char == "&" and i + 1 < len(source) and source[i + 1] == "&":
            tokens.append(("AND", "&&"))
            i += 2
            continue

        if char == "|" and i + 1 < len(source) and source[i + 1] == "|":
            tokens.append(("OR", "||"))
            i += 2
            continue

        # Single-character tokens

        if char == "(":
            tokens.append(("LPAREN", char))

        elif char == ")":
            tokens.append(("RPAREN", char))

        elif char == "{":
            tokens.append(("LBRACE", char))

        elif char == "}":
            tokens.append(("RBRACE", char))

        elif char == ",":
            tokens.append(("COMMA", char))

        elif char == "=":
            tokens.append(("EQUAL", char))

        elif char == ">":
            tokens.append(("GREATER", char))

        elif char == "<":
            tokens.append(("LESS", char))

        elif char == "!":
            tokens.append(("NOT", char))

        elif char == "+":
            tokens.append(("PLUS", char))

        elif char == "-":
            tokens.append(("MINUS", char))

        elif char == "*":
            tokens.append(("MULTIPLY", char))

        elif char == "/":
            tokens.append(("DIVIDE", char))

        elif char != " " and char != "\n" and char != "\r" and char != "\t":
            tokens.append(("UNKNOWN", char))

        i += 1

    if in_string:
        raise SyntaxError("Unterminated string")

    if word:
        tokens.append(("WORD", word))

    if number:
        tokens.append(("NUMBER", number))

    return tokens