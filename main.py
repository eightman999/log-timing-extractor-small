import os,re
from glob import glob
i=os.getenv("MAKEFUN_INPUT_DIR","/input")
o=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
p=glob(i+"/*.in")[0]
s=sum(map(int,re.findall(rb"took=(\d{1,30})ms",open(p,"rb").read())))
os.makedirs(o,exist_ok=True)
open(o+"/"+os.path.basename(p)[:-2]+"out","w").write(str(s))
