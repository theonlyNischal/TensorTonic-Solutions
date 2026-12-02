def value_multiplication_node(left: dict, right: dict, output_id: str) -> dict:
    """
    Returns the node dictionary with id, data, grad, op, and parents.
    """
    output = {}
    
    output["id"] = output_id
    output["data"] = left["data"] * right["data"]
    output["grad"] = 0.0
    output["op"] = "*"
    output["parents"] =[left, right]
    
    
    
    return output