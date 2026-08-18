import argparse

parser = argparse.ArgumentParser()
parser.add_argument("name", nargs="?", help="name to greet")
args = parser.parse_args()

if args.name:
    print(f"hello, {args.name}")
else:
    print("hello")
