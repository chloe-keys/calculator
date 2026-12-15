import pytest
from batch_calculator import process_calculation

def test_process_calculation():
	assert process_calculation("add", "2", "3") == ("OK", 5, "")
	assert process_calculation("power", "2", "4") == ("ERROR", "", "UNKNOWN_OPERATION")
	assert process_calculation("multiply", "two", "four") == ("ERROR", "", "INVALID_NUMBER")
	assert process_calculation("divide", "5", "0") == ("ERROR", "", "DIVISION_BY_ZERO")
