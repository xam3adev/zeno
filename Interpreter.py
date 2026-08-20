variables = {}
functions = {}


def interpret(ast):
    for statement in ast:

        # Register functions first
        if statement["type"] == "FUNCTION":
            functions[statement["name"]] = statement
            continue

        result = execute_statement(statement)

        if isinstance(result, tuple) and result[0] == "RETURN":
            break


def execute_block(statements):

    for statement in statements:

        result = execute_statement(statement)

        if result is not None:
            return result

    return None


def execute_statement(statement):

    statement_type = statement["type"]

    # =========================
    # VARIABLE
    # =========================

    if statement_type == "VARIABLE":

        value = evaluate(statement["value"])

        variables[statement["name"]] = value

        return None

    # =========================
    # FUNCTION
    # =========================

    if statement_type == "FUNCTION":

        functions[statement["name"]] = statement

        return None

    # =========================
    # FUNCTION CALL
    # =========================

    if statement_type == "CALL":

        return execute_call(statement)

    # =========================
    # IF
    # =========================

    if statement_type == "IF":

        for branch in statement["branches"]:

            condition = evaluate(branch["condition"])

            if condition:

                return execute_block(branch["body"])

        if statement["else"] is not None:

            return execute_block(statement["else"])

        return None

    # =========================
    # WHILE
    # =========================

    if statement_type == "WHILE":

        while evaluate(statement["condition"]):

            result = execute_block(statement["body"])

            if result == "BREAK":
                break

            if result == "CONTINUE":
                continue

            if isinstance(result, tuple) and result[0] == "RETURN":
                return result

        return None

    # =========================
    # FOR
    # =========================

    if statement_type == "FOR":

        start = evaluate(statement["start"])
        end = evaluate(statement["end"])
        step = evaluate(statement["step"])

        if step == 0:
            raise RuntimeError(
                "for step cannot be zero"
            )

        variable = statement["variable"]

        variables[variable] = start

        # Positive step
        if step > 0:

            while variables[variable] < end:

                result = execute_block(statement["body"])

                if result == "BREAK":
                    break

                if result == "CONTINUE":

                    variables[variable] += step
                    continue

                if isinstance(result, tuple) and result[0] == "RETURN":
                    return result

                variables[variable] += step

        # Negative step
        else:

            while variables[variable] > end:

                result = execute_block(statement["body"])

                if result == "BREAK":
                    break

                if result == "CONTINUE":

                    variables[variable] += step
                    continue

                if isinstance(result, tuple) and result[0] == "RETURN":
                    return result

                variables[variable] += step

        return None

    # =========================
    # BREAK
    # =========================

    if statement_type == "BREAK":

        return "BREAK"

    # =========================
    # CONTINUE
    # =========================

    if statement_type == "CONTINUE":

        return "CONTINUE"

    # =========================
    # RETURN
    # =========================

    if statement_type == "RETURN":

        if statement["value"] is None:

            return ("RETURN", None)

        value = evaluate(statement["value"])

        return ("RETURN", value)

    raise RuntimeError(
        f"Unknown statement type: {statement_type}"
    )


def execute_call(statement):

    name = statement["name"]

    # =========================
    # WRITE
    # =========================

    if name == "write":

        if len(statement["arguments"]) != 1:

            raise RuntimeError(
                "write() expects one argument"
            )

        value = evaluate(
            statement["arguments"][0]
        )

        print(value)

        return None

    # =========================
    # FUNCTION
    # =========================

    if name not in functions:

        raise NameError(
            f"Function '{name}' does not exist"
        )

    function = functions[name]

    arguments = statement["arguments"]
    parameters = function["parameters"]

    if len(arguments) != len(parameters):

        raise RuntimeError(
            f"Function '{name}' expects "
            f"{len(parameters)} arguments, "
            f"got {len(arguments)}"
        )

    # Save current variables
    old_variables = variables.copy()

    # Create function variables
    for i in range(len(parameters)):

        value = evaluate(arguments[i])

        variables[parameters[i]] = value

    result = execute_block(function["body"])

    # Restore previous variables
    variables.clear()
    variables.update(old_variables)

    if isinstance(result, tuple) and result[0] == "RETURN":

        return result[1]

    return None


def evaluate(node):

    node_type = node["type"]

    # =========================
    # NUMBER
    # =========================

    if node_type == "NUMBER":

        return node["value"]

    # =========================
    # STRING
    # =========================

    if node_type == "STRING":

        return node["value"]

    # =========================
    # BOOLEAN
    # =========================

    if node_type == "BOOLEAN":

        return node["value"]

    # =========================
    # VARIABLE
    # =========================

    if node_type == "VARIABLE":

        name = node["name"]

        if name not in variables:

            raise NameError(
                f"Variable '{name}' does not exist"
            )

        return variables[name]

    # =========================
    # READ
    # =========================

    if node_type == "READ":

        return input()

    # =========================
    # FUNCTION CALL
    # =========================

    if node_type == "CALL":

        return execute_call(node)

    # =========================
    # UNARY
    # =========================

    if node_type == "UNARY":

        value = evaluate(
            node["value"]
        )

        operator = node["operator"]

        if operator == "!":

            return not value

        raise RuntimeError(
            f"Unknown unary operator: {operator}"
        )

    # =========================
    # BINARY
    # =========================

    if node_type == "BINARY":

        left = evaluate(
            node["left"]
        )

        right = evaluate(
            node["right"]
        )

        operator = node["operator"]

        # Arithmetic

        if operator == "+":

            return left + right

        if operator == "-":

            return left - right

        if operator == "*":

            return left * right

        if operator == "/":

            return left / right

        # Comparison

        if operator == "==":

            return left == right

        if operator == "!=":

            return left != right

        if operator == ">":

            return left > right

        if operator == "<":

            return left < right

        if operator == ">=":

            return left >= right

        if operator == "<=":

            return left <= right

        # Logical

        if operator == "&&":

            return left and right

        if operator == "||":

            return left or right

        raise RuntimeError(
            f"Unknown operator: {operator}"
        )

    raise RuntimeError(
        f"Unknown expression type: {node_type}"
    )