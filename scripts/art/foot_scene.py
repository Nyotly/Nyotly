import re,os,sys
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../public/engine/templates/')   # adds look.foot + --foot: the page ends in its cover picture
for i in sys.argv[1:]:
    w=os.path.exists(f'{T}{i}/assets/wide.svg'); p=f'{T}{i}/config.js'; t=open(p).read()
    if 'foot:' not in t:
        if re.search(r"\n\s*look: \{",t): t=re.sub(r"(\n\s*look: \{) ?",r"\1 foot: '"+('wide' if w else 'scene')+"', ",t,1)
        else: t=re.sub(r"\n(\s*)decor: \{",r"\n\1look: { foot: '"+('wide' if w else 'scene')+r"' },\n\1decor: {",t,1)
        open(p,'w').write(t)
    p=f'{T}{i}/theme.css'; t=open(p).read()
    if '--foot:' not in t:
        u=f'/engine/templates/{i}/assets/'; t=t.rstrip('\n')+f'\n[data-theme="{i}"] .inv{{--foot:url({u}cover.svg)'+(f';--foot-wide:url({u}wide.svg)' if w else '')+'}\n'; open(p,'w').write(t)
    print(i,w,'foot:' in open(f'{T}{i}/config.js').read())
