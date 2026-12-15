import os,re;f,=os.listdir(p:='/input/');w=open(f'/output/{f[:-2]}out','w')
for g in re.findall(r'\D*S\D*',open(p+f).read()):
 c=g.find('\n',1);a=d=0;b,e=[1<<g.find(x)for x in'SE']
 for x in g[::-1]:a+=a+(x>'#')
 while b*(b&e<1):a^=b;b=(b*2|b//2|b<<c|b>>c)&a;d+=1
 print(d*(b>0)or-1,file=w)