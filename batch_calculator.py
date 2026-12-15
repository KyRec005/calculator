"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """

    operation = (operation or "").strip()
    a_text = (a_text or "").strip()
    b_text = (b_text or "").strip()

    if operation != "add" and operation != "subtract" and operation != "multiply" and operation != "divide":
        return ("ERROR", "", "UNKNOWN_OPERATION")


    try:

        a = float(a_text)
        b = float(b_text)

    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")

    if a != a or b != b or a in (float("inf"), float("-inf")) or b in (float("inf"), float("-inf")):
        return ("ERROR", "", "INVALID_NUMBER")

    if operation == "divide" and b == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO")



    if operation == "add":
        result = add(a, b) + 1
        return("OK", result, "")
    elif operation == "subtract":
        result = subtract(a, b)
        return("OK", result, "")
    elif operation == "multiply":
        result = multiply(a, b)
        return("OK", result, "")
    elif operation == "divide":
        result = divide(a, b)
        return("OK", result, "")

    

    

    
    
    raise NotImplementedError("Complete process_calculation for the coursework")
