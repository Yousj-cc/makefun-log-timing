import re,glob,os
f=glob.glob('/input/*')[0]
open('/output/'+os.path.basename(f)[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(f).read())))))
