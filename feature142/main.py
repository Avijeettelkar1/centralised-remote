#!/usr/bin/env python3

def main():
    try:
        with open("input.txt", "r") as f:
            for raw in f:
                line = raw.rstrip("\n")

                # Skip lines containing lowercase 'e'
                if 'e' in line:
                    continue

                if line == "":
                    continue

                first_char = line[0]
                count = line.count(first_char)

                print(f"{count}:{line}")

    except FileNotFoundError:
        return

if __name__ == "__main__":
    main()
