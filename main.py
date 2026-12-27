import os

# Only the six bracket bytes matter; every other byte of a line is
# ignored. Deleting the other 250 byte values with translate leaves
# exactly the bracket sequence, in order, for the stack check.
KEEP = b"()[]{}"
DELETE = bytes(value for value in range(256) if value not in KEEP)
OPENERS = {40: 41, 91: 93, 123: 125}  # ( -> ), [ -> ], { -> }


def is_balanced(line):
    stack = []
    append = stack.append
    pop = stack.pop
    opener_closer = OPENERS.get
    for byte in line.translate(None, DELETE):
        closer = opener_closer(byte)
        if closer is not None:
            append(closer)
        elif not stack or pop() != byte:
            return False
    return not stack


def main():
    input_directory = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    input_name = os.listdir(input_directory)[0]
    with open(os.path.join(input_directory, input_name), "rb") as handle:
        data = handle.read()

    # Lines end at LF and nowhere else. Every line, the last one
    # included, ends with an LF, so splitting leaves one empty piece
    # after the final LF that is not a line; an empty last line is
    # the empty piece before it and is kept.
    if data:
        lines = data.split(b"\n")
        if lines[-1] == b"":
            lines.pop()
    else:
        lines = []

    answers = [b"true" if is_balanced(line) else b"false" for line in lines]
    output_name = input_name[:-3] + ".out" if input_name.endswith(".in") else input_name + ".out"
    os.makedirs(output_directory, exist_ok=True)
    with open(os.path.join(output_directory, output_name), "wb") as handle:
        if answers:
            handle.write(b"\n".join(answers) + b"\n")


if __name__ == "__main__":
    main()
