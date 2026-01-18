from square import square_number

def test_case1():
    assert square_number(4) == "Number : 4\nSquare : 16"

def test_case2():
    assert square_number(0) == "Number : 0\nSquare : 0"

def test_case3():
    assert square_number(-5) == "Number : -5\nSquare : 25"