#!/usr/bin/env python3


def format_num(value: float) -> str:
    if value.is_integer():
        return str(int(value))
    return str(value)


def main() -> None:
    try:
        print("Enter the first number:")
        first = float(input())
        print("Enter the second number:")
        second = float(input())
    except ValueError:
        return

    result = first * second
    print(f"{format_num(first)} x {format_num(second)} = {format_num(result)}")

    if result > 0:
        print("The result is positive.")
    elif result < 0:
        print("The result is negative.")
    else:
        print("The result is positive and negative.")


if __name__ == "__main__":
    main()
