import os
import re
from glob import glob

TOOK_MS_PATTERN = re.compile(rb"took=(\d{1,30})ms")


def find_input_path(input_dir: str) -> str:
    return glob(os.path.join(input_dir, "*.in"))[0]


def sum_took_ms(data: bytes) -> int:
    return sum(int(digits) for digits in TOOK_MS_PATTERN.findall(data))


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    input_path = find_input_path(input_dir)
    with open(input_path, "rb") as src:
        total = sum_took_ms(src.read())

    os.makedirs(output_dir, exist_ok=True)
    output_name = os.path.basename(input_path)[:-2] + "out"
    with open(os.path.join(output_dir, output_name), "w") as dst:
        dst.write(str(total))


if __name__ == "__main__":
    main()
