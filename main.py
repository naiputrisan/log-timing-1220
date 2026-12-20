import re,glob
p=re.compile(rb'took=(\d{1,30})ms')
s=glob.glob('/input/*.in')[0]
open(f'/output/{s[7:-3]}.out','w').write(str(sum(map(int,p.findall(open(s,'rb').read())))))
