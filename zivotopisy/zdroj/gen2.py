import json
exec(open('gen.py').read().replace('for k in F: build(k)',''))
P=json.load(open('/home/claude/newf/pdfcfg.json'))
for k,c in P.items():
  D[k]=dict(D['eshop']); D[k]['sk']=c['sk']
  F[k]=(c['role2'],[c['lead'],c['short']],c['checks'])
  TOOLS[k]=c['tools']
  build(k)
