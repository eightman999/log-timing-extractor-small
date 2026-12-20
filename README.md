# log-timing-extractor-small

[![make.fun u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/eightman999/log-timing-extractor-small/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/eightman999/log-timing-extractor-small/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

An entry for [make.fun's u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34).

`main.py` reads the single `/input/<id>.in` log file, sums every millisecond value that appears as took=<1 to 30 digits>ms (the literal lowercase took= immediately followed by digits and then ms, anywhere on a line), and writes the exact decimal sum to `/output/<id>.out`. One regex findall collects the digit groups and Python ints sum them exactly at any size.
