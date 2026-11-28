def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    if temp < 0:
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")
    if temp > 40:
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")
    return temp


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

    try:
        print("\nInput data is '100'")
        input_temperature("100")
    except ValueError as ex:
        print(f"Caught input_temperature error: {ex}")

    try:
        print("\nInput data is '-50'")
        input_temperature("-50")
    except ValueError as ex:
        print(f"Caught input_temperature error: {ex}")
    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===\n")
    test_temperature()
