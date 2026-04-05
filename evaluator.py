def evaluate_code_output(expected, actual):
    if expected == actual:
        return "Correct"
    
    if expected.strip().lower() == actual.strip().lower():
        return "Minor formatting issue"
    
    return "Incorrect"


def test_cases():
    cases = [
        ("Hello World", "Hello World"),
        ("Hello World", "hello world"),
        ("Hello World", "HelloWorld"),
    ]

    for expected, actual in cases:
        result = evaluate_code_output(expected, actual)
        print(f"Expected: {expected} | Actual: {actual} -> {result}")


if __name__ == "__main__":
    test_cases()
