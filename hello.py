"""
hello-github のメインスクリプト
"""
from greeting import greet


def main():
    print("=" * 40)
    print("  Welcome to my first GitHub repo!")
    print("=" * 40)
    print(greet("World"))
    print(greet("Yuto"))


if __name__ == "__main__":
    main()
