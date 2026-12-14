#!/usr/bin/env python3


def main() -> None:
    try:
        number = float(input())
    except ValueError:
        return

    if number == 0:
        print("This number is equal to zero.")
    else:
        print("This number is different from zero.")


if __name__ == "__main__":
    main()
