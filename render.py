"""Build the profile cards from public GitHub activity using the GitHub CLI."""
import collections
import itertools
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

query = """
query($after: String) {
  search(query:"author:Rishigit222 is:pr is:merged is:public",type:ISSUE,first:1) {
    issueCount
  }
  user(login:"Rishigit222") {
    contributionsCollection {
      contributionCalendar {
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
    repositories(first:100,after:$after,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER) {
      pageInfo { hasNextPage endCursor }
      nodes { stargazerCount languages(first:100){edges{size node{name}}} }
    }
  }
}
"""
repos = []
args = ['gh','api','graphql','-f','query='+query]
while True:
    data = json.loads(subprocess.check_output(args))['data']
    page = data['user']['repositories']
    repos.extend(page['nodes'])
    if not page['pageInfo']['hasNextPage']:
        break
    args = args[:5] + ['-f','after='+page['pageInfo']['endCursor']]

merged = data['search']['issueCount']
weeks = data['user']['contributionsCollection']['contributionCalendar']['weeks']
days = [(d['date'],d['contributionCount']) for w in weeks for d in w['contributionDays']]
if len(days)<365 or not repos:
    raise ValueError('Incomplete GitHub response')
stars=sum(r['stargazerCount'] for r in repos)
langs=collections.Counter()
for r in repos:
 for e in r['languages']['edges']:langs[e['node']['name']]+=e['size']
date=days[-1][0]
counts=[n for d,n in days]
best=max((len(list(g)) for v,g in itertools.groupby(counts,key=bool) if v),default=0)
cur=len(list(itertools.takewhile(bool,reversed(counts if counts[-1] else counts[:-1]))))
active=sum(map(bool,counts))
s='<svg xmlns="http://www.w3.org/2000/svg" width="960" height="528" viewBox="0 0 960 528" font-family="Verdana,sans-serif">'
def rect(x,y,w,h,c='#091427',r=16):
 global s
 s+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'
def t(x,y,label,size=18,c='#eef6ff',a='start',w=400):
 global s
 s+=f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" text-anchor="{a}" font-weight="{w}">{escape(str(label))}</text>'
colors=['#5ef5da','#b39aff','#69bbff','#ffc675','#ff91ac','#b5cadf']
for x,title in [(0,'GitHub stats'),(488,'Contribution streak')]:
 rect(x,0,472,184);t(x+24,38,title,22,colors[0 if not x else 1],'start',700)
for i,(n,l) in enumerate([(sum(counts),'Contributions'),(merged,'Merged PRs'),(stars,'Stars'),(cur,'Current (days)'),(best,'Best (days)'),(active,'Active days')]):
 x=88+i%3*148+488*(i//3)
 t(x,108,n,40,'#fff','middle',700);t(x,146,l,16,colors[5],'middle')
rect(0,198,960,150);t(24,234,'Most used languages',22,colors[0],'start',700)
top=langs.most_common(5);total=sum(langs.values())
if len(langs)>5:top.append(('Other',total-sum(n for _,n in top)))
x=24;labels=[]
for i,(name,n) in enumerate(top):
 width=912*n/total;rect(x,255,width,14,colors[i],0);x+=width
 label=f'{name} {n/total:.1%}';labels.append(label)
 t(24+i%3*310,300+i//3*30,label,17,colors[i])
rect(0,362,960,166);t(24,397,'Milestone trophies',22,colors[3],'start',700)
for i,(n,l) in enumerate([(merged,'Merged PRs'),(len(repos),'Original repos'),(best,'Day streak'),(len(langs),'Languages')]):
 x=35+i*233
 s+=f'<g transform="translate({x} 440)" fill="{colors[i]}"><path d="M7 0H41Q41 29 27 31V40H36V45H12V40H21V31Q7 29 7 0"/><path d="M9 5H1Q1 21 15 21M39 5H47Q47 21 33 21" fill="none" stroke="{colors[i]}" stroke-width="3"/><path fill="#091427" d="M24 5L27 11L34 12L29 17L30 24L24 20L18 24L19 17L14 12L21 11Z"/></g>'
 t(x+61,459,n,27,'#fff','start',700);t(x+61,487,l,16,colors[5])
s+='</svg>';ET.fromstring(s)

out=Path('output')
out.mkdir(exist_ok=True)
(out/'stats.svg').write_text(s,encoding='utf8')
print(date, sum(counts), 'contributions,',merged,'public merged PRs,',cur,'day streak')

s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 194" width="960" height="194" font-family="Verdana,sans-serif">'
rect(0,0,960,194)
t(32,35,f'{active} active days   /   {best}-day longest streak',19)
t(926,35,f'{days[0][0]} to {date}',16,colors[5],'end')
palette=dict(zip(['NONE','FIRST_QUARTILE','SECOND_QUARTILE','THIRD_QUARTILE','FOURTH_QUARTILE'],['#1b2b46','#225379','#258eaa','#32c7c5','#63ffe0']))
points=[]
step=min(17,896/max(1,len(weeks)-1))
for col,week in enumerate(weeks):
    for row,d in enumerate(week['contributionDays']):
        x,y=32+step*col,57+17*row
        rect(x,y,13,13,palette[d['contributionLevel']],3)
        points.append((row,col,x+6.5,y+6.5))
points.sort(key=lambda p:(p[0],p[1]*(-1)**p[0]))
path='M'+' L'.join(f'{x:g},{y:g}' for _,_,x,y in points)
for i in reversed(range(8)):
    color=['#ffffff','#ddd2ff','#c6adff','#b699ff','#a077ff','#905dfc','#864afd','#733aca'][i]
    s+=f'<circle r="{7-i*.42}" fill="{color}"><animateMotion dur="32s" repeatCount="indefinite" begin="-{1-i*.085}s" path="{path}"/></circle>'
s+='</svg>'
ET.fromstring(s)
(out/'activity.svg').write_text(s,encoding='utf8')

# Use the same API result for the README table and the trophy.
badge = f"""<svg xmlns="http://www.w3.org/2000/svg" width="145" height="26" viewBox="0 0 145 26">
<title>{merged} merged PRs</title>
<rect width="145" height="26" rx="6" fill="#101d34"/>
<text x="72.5" y="18" text-anchor="middle" font-family="Verdana,sans-serif" font-size="14" font-weight="bold" fill="#5ef5da">{merged} merged PRs</text>
</svg>"""
ET.fromstring(badge)
(out/'merged.svg').write_text(badge, encoding='utf8')
