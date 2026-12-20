import glob
import os
import re

TOOK_MS = re.compile(rb"took=(\d{1,30})ms")


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    input_path = glob.glob(os.path.join(input_dir, "*.in"))[0]

    with open(input_path, "rb") as src:
        data = src.read()

    total = sum(int(digits) for digits in TOOK_MS.findall(data))

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(
        output_dir, os.path.basename(input_path)[:-2] + "out"
    )
    with open(output_path, "w") as dst:
        dst.write(str(total))


if __name__ == "__main__":
    main()
