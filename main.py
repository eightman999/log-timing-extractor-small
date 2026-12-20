import re, os, glob
f = glob.glob(os.environ.get("MAKEFUN_INPUT_DIR", "/input") + "/*.in")[0]
s = sum(map(int, re.findall(rb"took=(\d{1,30})ms", open(f, "rb").read())))
o = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(o, exist_ok=True)
open(o + "/" + os.path.basename(f)[:-2] + "out", "w").write(str(s))
