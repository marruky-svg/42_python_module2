def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    try:
        print("Input data is '25'")
        temp = input_temperature("25")
        print(f"Temperature is now {temp}°C\n")
    except ValueError as ex:
        print(f"Caught input_temperature error: {ex}")

    try:
        print("Input data is 'abc'")
        input_temperature("abc")
    except ValueError as ex:
        print(f"Caught input_temperature error: {ex}")
    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature ===\n")
    test_temperature()
