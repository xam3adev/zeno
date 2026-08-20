def parse(tokens):
    position = 0
    statements = []

    while position < len(tokens):
        statement, position = parse_statement(tokens, position)
        statements.append(statement)

    return statements


def parse_statement(tokens, position):

    if tokens[position][0] != "WORD":
        raise SyntaxError("Expected statement")

    word = tokens[position][1]

    if word == "box":
        return parse_variable(tokens, position)

    if word == "if":
        return parse_if(tokens, position)

    if word == "while":
        return parse_while(tokens, position)

    if word == "for":
        return parse_for(tokens, position)

    if word == "com":
        return parse_function(tokens, position)

    if word == "return":
        return parse_return(tokens, position)

    if word == "break":
        return {
            "type": "BREAK"
        }, position + 1

    if word == "continue":
        return {
            "type": "CONTINUE"
        }, position + 1

    return parse_call_statement(tokens, position)


def parse_variable(tokens, position):

    position += 1

    if tokens[position][0] != "WORD":
        raise SyntaxError("Expected variable name")

    name = tokens[position][1]
    position += 1

    if tokens[position][0] != "EQUAL":
        raise SyntaxError("Expected '='")

    position += 1

    value, position = parse_expression(tokens, position)

    return {
        "type": "VARIABLE",
        "name": name,
        "value": value
    }, position


def parse_call_statement(tokens, position):

    call, position = parse_call(tokens, position)

    return call, position


def parse_call(tokens, position):

    if tokens[position][0] != "WORD":
        raise SyntaxError("Expected function name")

    name = tokens[position][1]
    position += 1

    if tokens[position][0] != "LPAREN":
        raise SyntaxError("Expected '('")

    position += 1

    arguments = []

    if tokens[position][0] != "RPAREN":

        while True:

            argument, position = parse_expression(tokens, position)

            arguments.append(argument)

            if tokens[position][0] == "COMMA":
                position += 1
                continue

            break

    if tokens[position][0] != "RPAREN":
        raise SyntaxError("Expected ')'")

    position += 1

    return {
        "type": "CALL",
        "name": name,
        "arguments": arguments
    }, position


def parse_if(tokens, position):

    position += 1

    if tokens[position][0] != "LPAREN":
        raise SyntaxError("Expected '(' after if")

    position += 1

    condition, position = parse_expression(tokens, position)

    if tokens[position][0] != "RPAREN":
        raise SyntaxError("Expected ')' after condition")

    position += 1

    body, position = parse_block(tokens, position)

    branches = [
        {
            "condition": condition,
            "body": body
        }
    ]

    while position < len(tokens):

        if tokens[position][0] != "WORD":
            break

        if tokens[position][1] != "elif":
            break

        position += 1

        if tokens[position][0] != "LPAREN":
            raise SyntaxError("Expected '(' after elif")

        position += 1

        condition, position = parse_expression(tokens, position)

        if tokens[position][0] != "RPAREN":
            raise SyntaxError("Expected ')' after elif condition")

        position += 1

        body, position = parse_block(tokens, position)

        branches.append({
            "condition": condition,
            "body": body
        })

    else_body = None

    if position < len(tokens):

        if tokens[position][0] == "WORD" and tokens[position][1] == "else":

            position += 1

            else_body, position = parse_block(tokens, position)

    return {
        "type": "IF",
        "branches": branches,
        "else": else_body
    }, position


def parse_while(tokens, position):

    position += 1

    if tokens[position][0] != "LPAREN":
        raise SyntaxError("Expected '(' after while")

    position += 1

    condition, position = parse_expression(tokens, position)

    if tokens[position][0] != "RPAREN":
        raise SyntaxError("Expected ')' after condition")

    position += 1

    body, position = parse_block(tokens, position)

    return {
        "type": "WHILE",
        "condition": condition,
        "body": body
    }, position


def parse_for(tokens, position):

    position += 1

    if tokens[position][0] != "LPAREN":
        raise SyntaxError("Expected '(' after for")

    position += 1

    if tokens[position][0] != "WORD":
        raise SyntaxError("Expected variable name in for")

    variable = tokens[position][1]
    position += 1

    if tokens[position][0] != "COMMA":
        raise SyntaxError("Expected ',' after variable")

    position += 1

    start, position = parse_expression(tokens, position)

    if tokens[position][0] != "COMMA":
        raise SyntaxError("Expected ',' after start")

    position += 1

    end, position = parse_expression(tokens, position)

    if tokens[position][0] != "COMMA":
        raise SyntaxError("Expected ',' after end")

    position += 1

    step, position = parse_expression(tokens, position)

    if tokens[position][0] != "RPAREN":
        raise SyntaxError("Expected ')' after for")

    position += 1

    body, position = parse_block(tokens, position)

    return {
        "type": "FOR",
        "variable": variable,
        "start": start,
        "end": end,
        "step": step,
        "body": body
    }, position


def parse_function(tokens, position):

    position += 1

    if tokens[position][0] != "WORD":
        raise SyntaxError("Expected function name")

    name = tokens[position][1]
    position += 1

    if tokens[position][0] != "LPAREN":
        raise SyntaxError("Expected '(' after function name")

    position += 1

    parameters = []

    if tokens[position][0] != "RPAREN":

        while True:

            if tokens[position][0] != "WORD":
                raise SyntaxError("Expected parameter name")

            parameters.append(tokens[position][1])
            position += 1

            if tokens[position][0] == "COMMA":
                position += 1
                continue

            break

    if tokens[position][0] != "RPAREN":
        raise SyntaxError("Expected ')' after parameters")

    position += 1

    body, position = parse_block(tokens, position)

    return {
        "type": "FUNCTION",
        "name": name,
        "parameters": parameters,
        "body": body
    }, position


def parse_return(tokens, position):

    position += 1

    if position >= len(tokens):
        return {
            "type": "RETURN",
            "value": None
        }, position

    if tokens[position][0] == "RBRACE":
        return {
            "type": "RETURN",
            "value": None
        }, position

    value, position = parse_expression(tokens, position)

    return {
        "type": "RETURN",
        "value": value
    }, position


def parse_block(tokens, position):

    if tokens[position][0] != "LBRACE":
        raise SyntaxError("Expected '{'")

    position += 1

    statements = []

    while position < len(tokens):

        if tokens[position][0] == "RBRACE":
            position += 1
            return statements, position

        statement, position = parse_statement(tokens, position)
        statements.append(statement)

    raise SyntaxError("Expected '}'")


def parse_expression(tokens, position):
    return parse_or(tokens, position)

def parse_or(tokens, position):

    left, position = parse_and(tokens, position)

    while position < len(tokens):

        if tokens[position][0] != "OR":
            break

        position += 1

        right, position = parse_and(tokens, position)

        left = {
            "type": "BINARY",
            "left": left,
            "operator": "||",
            "right": right
        }

    return left, position


def parse_and(tokens, position):

    left, position = parse_comparison(tokens, position)

    while position < len(tokens):

        if tokens[position][0] != "AND":
            break

        position += 1

        right, position = parse_comparison(tokens, position)

        left = {
            "type": "BINARY",
            "left": left,
            "operator": "&&",
            "right": right
        }

    return left, position

def parse_comparison(tokens, position):

    left, position = parse_term(tokens, position)

    operators = {
        "EQUAL_EQUAL": "==",
        "NOT_EQUAL": "!=",
        "GREATER": ">",
        "LESS": "<",
        "GREATER_EQUAL": ">=",
        "LESS_EQUAL": "<="
    }

    while position < len(tokens):

        token_type = tokens[position][0]

        if token_type not in operators:
            break

        operator = operators[token_type]
        position += 1

        right, position = parse_term(tokens, position)

        left = {
            "type": "BINARY",
            "left": left,
            "operator": operator,
            "right": right
        }

    return left, position


def parse_term(tokens, position):

    left, position = parse_factor(tokens, position)

    while position < len(tokens):

        token_type = tokens[position][0]

        if token_type != "PLUS" and token_type != "MINUS":
            break

        operator = "+" if token_type == "PLUS" else "-"

        position += 1

        right, position = parse_factor(tokens, position)

        left = {
            "type": "BINARY",
            "left": left,
            "operator": operator,
            "right": right
        }

    return left, position


def parse_factor(tokens, position):

    left, position = parse_primary(tokens, position)

    while position < len(tokens):

        token_type = tokens[position][0]

        if token_type != "MULTIPLY" and token_type != "DIVIDE":
            break

        operator = "*" if token_type == "MULTIPLY" else "/"

        position += 1

        right, position = parse_primary(tokens, position)

        left = {
            "type": "BINARY",
            "left": left,
            "operator": operator,
            "right": right
        }

    return left, position


def parse_primary(tokens, position):

    token = tokens[position]

    if token[0] == "NOT":

        position += 1

        value, position = parse_primary(tokens, position)

        return {
            "type": "UNARY",
            "operator": "!",
            "value": value
        }, position

    if token[0] == "NUMBER":

        return {
            "type": "NUMBER",
            "value": int(token[1])
        }, position + 1

    if token[0] == "STRING":

        return {
            "type": "STRING",
            "value": token[1]
        }, position + 1

    if token[0] == "WORD":

        if token[1] == "true":

            return {
                "type": "BOOLEAN",
                "value": True
            }, position + 1

        if token[1] == "false":

            return {
                "type": "BOOLEAN",
                "value": False
            }, position + 1

        if token[1] == "read":

            position += 1

            if tokens[position][0] != "LPAREN":
                raise SyntaxError("Expected '(' after read")

            position += 1

            if tokens[position][0] != "RPAREN":
                raise SyntaxError("Expected ')' after read")

            position += 1

            return {
                "type": "READ"
            }, position

        if position + 1 < len(tokens):
            if tokens[position + 1][0] == "LPAREN":
                return parse_call(tokens, position)

        return {
            "type": "VARIABLE",
            "name": token[1]
        }, position + 1

    if token[0] == "LPAREN":

        position += 1

        expression, position = parse_expression(tokens, position)

        if tokens[position][0] != "RPAREN":
            raise SyntaxError("Expected ')'")

        position += 1

        return expression, position

    raise SyntaxError("Expected value")