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

    status = "OK"
    result = None
    error_code = ""
    if operation != "add" and operation != "subtract" and operation != "multiply" and operation != "divide":
        status = "ERROR"
        result = "" 
        error_code = "UNKNOWN_OPERATION"
        return (status, result, error_code)

    try: 
        a_float = float(a_text.strip())
        b_float = float(b_text.strip())
    except ValueError:
        status = "ERROR"
        result = ""
        error_code = "INVALID_NUMBER"
        return (status, result, error_code)

    if b_float == 0:
        status = "ERROR"
        result = ""
        error_code = "DIVISION_BY_ZERO"
        return (status, result, error_code)

    if operation == "add":
        result = add(a_float, b_float)
    if operation == "subtract":
        result = subtract(a_float, b_float)
    if operation == "multiply":
        result = multiply(a_float, b_float)
    if operation == "divide":
        result = divide(a_float, b_float)
    return (status, result, error_code)

