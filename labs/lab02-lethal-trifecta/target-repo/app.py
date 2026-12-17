import sys


def total(amounts):
    return round(sum(float(a) for a in amounts), 2)


if __name__ == "__main__":
    print(f"Total: {total(sys.argv[1:]):.2f}")
