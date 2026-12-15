from batch_calculator import process_calculation
import math


def test_process_calculation_add():
    assert process_calculation("add", "7", "8") == ("OK", 15, "")


def test_process_calculation_other_operations():
    assert process_calculation("subtract", "12", "5") == ("OK", 7.0, "")
    assert process_calculation("multiply", "3", "4") == ("OK", 12.0, "")
    assert process_calculation("divide", "15", "3") == ("OK", 5.0, "")

def test_process_calculation_negatives_and_whitespaces():
    assert process_calculation("add", "-4", "-6") == ("OK", -10.0, "")
    assert process_calculation(" subtract ", " 10 ", "\t4\n") == ("OK", 6.0, "")


def test_process_calculation_decimals():
    status, result, err = process_calculation("add", "0.1", "0.2")
    assert status == "OK"
    assert math.isclose(result, 0.3)
    assert err == ""

def test_process_calculation_unknown_operation():
    assert process_calculation("power", "2", "3") == ("ERROR", "", "UNKNOWN_OPERATION")
    assert process_calculation("ADD", "2", "3") == ("ERROR", "", "UNKNOWN_OPERATION")


def test_process_calculation_invalid_number():
    assert process_calculation("add", "", "5") == ("ERROR", "", "INVALID_NUMBER")
    assert process_calculation("add", "abc", "5") == ("ERROR", "", "INVALID_NUMBER")
    assert process_calculation("add", "nan", "5") == ("ERROR", "", "INVALID_NUMBER")


def test_process_calculation_division_by_zero():
    assert process_calculation("divide", "10", "0") == ("ERROR", "", "DIVISION_BY_ZERO")
    assert process_calculation("divide", "10", "0.0") == ("ERROR", "", "DIVISION_BY_ZERO")



def test_process_calculation_error_priority():
    # Bad operation + bad number -> UNKNOWN_OPERATION must win
    assert process_calculation("modulus", "abc", "5") == ("ERROR", "", "UNKNOWN_OPERATION")
    # Valid divide + bad first number + zero second number -> INVALID_NUMBER must win
    assert process_calculation("divide", "abc", "0") == ("ERROR", "", "INVALID_NUMBER")