import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    # Bytes path: no text decoding of a multi-megabyte line. An ASCII
    # digit's byte value has the same parity as the digit itself
    # ('0' is 48), so the last byte alone decides evenness and odd
    # integers never reach int() at all.
    total = 0
    for tok in data.split():
        if not tok[-1] & 1:
            x = int(tok)
            total += x * x
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, name[:-3] + ".out")
    with open(out_path, "wb") as f:
        f.write(str(total).encode("ascii") + b"\n")
    os.chmod(out_path, 0o644)


main()
