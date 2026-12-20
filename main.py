import re;print(sum(map(float,re.findall(r'took=([\d.]+) ?ms',open(0).read()))))
