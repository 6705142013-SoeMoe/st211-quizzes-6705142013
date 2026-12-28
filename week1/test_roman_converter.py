import re

def convert(number: str) -> int:
    """Converts a Roman numeral string to an integer after validating input."""

    if not isinstance(number, str) or not number:
        raise ValueError("Input must be a non-empty string.")

    # Standardize to uppercase and remove surrounding spaces
    number = number.upper().strip()

    # Validate Roman numeral format
    valid_roman_pattern = (
        r"^M{0,3}(CM|CD|D?C{0,3})"
        r"(XC|XL|L?X{0,3})"
        r"(IX|IV|V?I{0,3})$"
    )

    if not re.match(valid_roman_pattern, number):
        raise ValueError(f"Invalid Roman numeral input: '{number}'")

    values = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000
    }

    total = 0
    n = len(number)

    for i in range(n):
        current_val = values[number[i]]

        # Subtract when the current symbol is smaller than the next one
        if i + 1 < n and current_val < values[number[i + 1]]:
            total -= current_val
        else:
            total += current_val

    return total


# --------------------------------------------------
# TESTS
# --------------------------------------------------

def test_single_symbols():
    assert convert("I") == 1
    assert convert("V") == 5
    assert convert("M") == 1000


def test_additive_combinations():
    assert convert("III") == 3
    assert convert("VI") == 6
    assert convert("XVI") == 16


def test_subtractive_combinations():
    assert convert("IV") == 4
    assert convert("IX") == 9
    assert convert("XL") == 40
    assert convert("XC") == 90


def test_complex_valid_inputs():
    assert convert("XIX") == 19
    assert convert("MCMXCIV") == 1994


def test_invalid_subtraction_and_repetition():

    # VX should raise ValueError
    try:
        convert("VX")
        assert False
    except ValueError:
        assert True

    # XXC should raise ValueError
    try:
        convert("XXC")
        assert False
    except ValueError:
        assert True

    # IIII should raise ValueError
    try:
        convert("IIII")
        assert False
    except ValueError:
        assert True

    # VV should raise ValueError
    try:
        convert("VV")
        assert False
    except ValueError:
        assert True


def test_invalid_characters():

    # ABC should raise ValueError
    try:
        convert("ABC")
        assert False
    except ValueError:
        assert True

    # Empty string should raise ValueError
    try:
        convert("")
        assert False
    except ValueError:
        assert True


# --------------------------------------------------
# NORMAL PROGRAM
# --------------------------------------------------

if __name__ == "__main__":
    print("Roman numeral converter. Press Ctrl + C to exit.")

    while True:
        try:
            roman_number = input("Enter a Roman numeral: ")
            print(convert(roman_number))

        except ValueError as error:
            print(error)

        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break