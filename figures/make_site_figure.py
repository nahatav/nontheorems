"""Writes the framework figure into site/index.html as inline SVG, between the framework markers.
usage: python figures/make_site_figure.py      needs numpy. The drawing itself comes from draw_framework.py."""
import re,os,sys
here=os.path.dirname(os.path.abspath(__file__));src=open(f'{here}/draw_framework.py',encoding='utf8').read()
ns={};argv,sys.argv=sys.argv,['','.'];exec(src[:src.index('\ndef header')],ns);sys.argv=argv
c=ns['THEME']['light'];svg=ns['framework'](c)[2].replace(' '+ns['FONT'],'').replace('rx="20"','rx="12.5"')
def split(s,x):                       # cut the drawing at one of the arrows between its parts
    m=re.search(f'<path d="{x}"[^>]*/>',s);return s[:m.start()],m[0],s[m.end():]
collect,a1,rest=split(svg,'M212 212 H252');middle,a2,verify=split(rest,'M754 212 H792')
dots={}                               # the dot field as one path per colour and size, to keep the page small
def dot(m):dots.setdefault((m[4],m[3]),[]).append(f'M{float(m[1]):g} {float(m[2]):g}h0');return ''
collect=re.sub(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="(1\.75|2\.1)" fill="(#\w+)" />',dot,collect)
collect+=''.join(f'<path d="{"".join(p)}" stroke="{f}" stroke-width="{2*float(r):g}" stroke-linecap="round"/>' for (f,r),p in dots.items())
for name,to in (('Refuted','#counterexamples'),('Still open','#open')):
    row=re.search(rf'<circle[^>]*/><text[^>]*>{name}</text><text[^>]*>[^<]*</text>',verify)[0];verify=verify.replace(row,f'<a href="{to}">{row}</a>')
part=lambda k,box,b:f'<svg class="{k}" viewBox="{box}">{b}</svg>'
out='\n'.join((part('p1','0 0 204 542',collect),part('to','204 0 60 542',a1),part('p2','266 0 482 542',middle),part('to','746 0 58 542',a2),part('p3','804 0 200 542',verify)))
page=f'{here}/../site/index.html';s=open(page,encoding='utf8').read()
s,k=re.subn(r'(<!-- framework -->).*?(<!-- /framework -->)',lambda m:f'{m[1]}\n{out}\n{m[2]}',s,flags=re.S);assert k==1
open(page,'w',encoding='utf8',newline='\n').write(s)
