import glob,re
print(sum(map(int,re.findall('took=(\d+)ms',open(f:=glob.glob('/i*/*')[0]).read()))),file=open(f.replace('in','out'),'w'))