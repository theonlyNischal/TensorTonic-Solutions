def value_addition_node(left: dict, right: dict, output_id: str) -> dict:
    """
    Returns an addition node with id, data, grad, op, and the original parents.
    """

    output = {}
    output["id"] = output_id
    output["data"] = left["data"] + right["data"]
    output["grad"] = 0.0
    output["op"] = "+"
    output["parents"] =[left, right]


    return output
