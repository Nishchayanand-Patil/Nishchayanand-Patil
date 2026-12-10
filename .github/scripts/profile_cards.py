"""Generate self-hosted profile cards from GitHub's authenticated GraphQL API."""
import os, json, urllib.request, collections, datetime, sys
from pathlib import Path
from html import escape
A=Path(__file__).resolve().parents[2]/'assets'
BG='#0B1020'; PANEL='#11182C'; BORDER='#293451'; PURPLE='#A78BFA'; CYAN='#67E8F9'; MINT='#86EFAC'; WHITE='#F1F5FF'; MUTED='#9CAAC6'
def text(x,y,s,color=WHITE,size=20,weight='normal',anchor='start'):
 return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" font-family="monospace">{escape(str(s))}</text>'
def rect(x,y,w,h,fill,stroke='none'):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}"/>'
def card(name,title,h,body,tag='GITHUB / LIVE DATA'):
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img"><title>{escape(title)}</title>'+rect(0,0,1200,h,BG)+rect(12,12,1176,h-24,BG,BORDER)+rect(15,15,1170,44,PANEL)+rect(29,31,10,10,MINT)+text(53,43,title,PURPLE,22,'bold')+text(1164,42,tag,MUTED,16,anchor='end')+body+'</svg>'
 (A/name).write_text(svg,encoding='utf-8')
FILES={'github-trophies.svg':'GITHUB MILESTONES // TROPHY VAULT','github-stats.svg':'ACCOUNT STATISTICS','github-languages.svg':'PUBLIC REPOSITORY LANGUAGES','github-streak.svg':'CONTRIBUTION STREAK','github-activity.svg':'CONTRIBUTION FLOW // LAST 52 WEEKS','github-snake-dark.svg':'CONTRIBUTION SNAKE'}
def placeholder():
 for name,title in FILES.items():
  card(name,title,148,text(42,101,'AWAITING FIRST WORKFLOW RUN',CYAN,23,'bold')+text(42,126,'Actions > Refresh pixel profile > Run workflow',MUTED,16), 'SYSTEM / INITIALIZING')
def gql(query,variables):
 req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query,'variables':variables}).encode(),headers={'Authorization':'Bearer '+os.environ['GITHUB_TOKEN'],'Content-Type':'application/json','User-Agent':'pixel-profile-workflow'})
 with urllib.request.urlopen(req,timeout=45) as response: data=json.load(response)
 if data.get('errors'): raise RuntimeError(str(data['errors']))
 return data['data']
def metrics(items):
 b=''; n=len(items); w=(1120-(n-1)*12)/n
 for i,(label,value,col) in enumerate(items):
  x=40+i*(w+12); b+=rect(x,76,w,92,PANEL,BORDER)+rect(x+12,89,8,8,col)+text(x+25,98,label,MUTED,15,'bold')+text(x+14,147,value,col,34,'bold')
 return b
def render(u, repos):
 c=u['contributionsCollection']; cal=c['contributionCalendar']; weeks=cal['weeks']; days=sorted([(d['date'],d['contributionCount']) for w in weeks for d in w['contributionDays']]); total=cal['totalContributions']; commits=c['totalCommitContributions']; prs=c['totalPullRequestContributions']; issues=c['totalIssueContributions']; reviews=c['totalPullRequestReviewContributions']; stars=sum(r['stargazerCount'] for r in repos); repo_count=len(repos); followers=u['followers']['totalCount'];
 card('github-stats.svg','ACCOUNT STATISTICS // LAST 12 MONTHS',210,metrics([('CONTRIBUTIONS',total,PURPLE),('COMMITS',commits,CYAN),('PULL REQUESTS',prs,MINT),('ISSUES',issues,PURPLE)])+text(40,193,'Calendar contributions visible to the workflow token',MUTED,15))
 card('github-trophies.svg','GITHUB MILESTONES // TROPHY VAULT',210,metrics([('PUBLIC REPOS',repo_count,PURPLE),('STARS EARNED',stars,CYAN),('FOLLOWERS',followers,MINT),('PR REVIEWS',reviews,PURPLE)])+text(40,193,'Actual GitHub counts; PR reviews cover the last 12 months',MUTED,15))
 langs=collections.Counter()
 for r in repos:
  for e in r['languages']['edges']: langs[e['node']['name']]+=e['size']
 top=langs.most_common(8); denom=sum(langs.values()); body=''; colors=[PURPLE,CYAN,MINT,'#F59E0B','#818CF8','#F472B6','#60A5FA','#94A3B8'];
 if not denom: body=text(40,105,'No language bytes reported for public, non-fork repositories.',MUTED,20)
 else:
  for i,(lang,n) in enumerate(top):
   y=78+(i//2)*43; x=40+(i%2)*560; p=n/denom*100; body+=text(x,y+14,lang,WHITE,17,'bold')+text(x+510,y+14,f'{p:.1f}%',colors[i],17,anchor='end')+rect(x,y+22,510,8,BORDER)+rect(x,y+22,510*p/100,8,colors[i])
  body+=text(40,274,'Share of reported language bytes in public, non-fork repositories (top 10 languages per repo).',MUTED,14)
 card('github-languages.svg','TECH TELEMETRY // LANGUAGE MIX',296,body)
 longest=run=0
 for _,n in days:
  run=run+1 if n else 0; longest=max(longest,run)
 recent=list(days)
 if recent and recent[-1][1]==0 and recent[-1][0]==datetime.datetime.now(datetime.timezone.utc).date().isoformat(): recent.pop()
 current=0
 for _,n in reversed(recent):
  if not n: break
  current+=1
 card('github-streak.svg','CONTRIBUTION STREAK // LAST 12 MONTHS',210,metrics([('CURRENT STREAK',f'{current} DAYS',CYAN),('LONGEST STREAK',f'{longest} DAYS',PURPLE),('ACTIVE DAYS',sum(n>0 for _,n in days),MINT)])+text(40,193,'Current streak allows for an unfinished UTC day.',MUTED,15))
 counts=[sum(d['contributionCount'] for d in w['contributionDays']) for w in weeks]; peak=max(counts+[1]); peak=max(peak,1); b=text(40,95,f'{total:,} contributions / {len(counts)} calendar weeks',WHITE,19,'bold'); barw=1120/max(len(counts),1)
 for i,n in enumerate(counts):
  h=135*n/peak; x=40+i*barw; b+=rect(x,253,barw-4,4,BORDER)+rect(x,253-h,barw-4,h,CYAN if n==peak else PURPLE)
 if days: b+=text(40,282,days[0][0],MUTED,15)+text(1160,282,days[-1][0],MUTED,15,anchor='end')
 card('github-activity.svg','CONTRIBUTION FLOW // WEEKLY ACTIVITY',308,b)
if __name__=='__main__':
 if '--placeholder' in sys.argv: placeholder(); sys.exit()
 login=os.environ['PROFILE_LOGIN']; query='''query($login:String!,$cursor:String){user(login:$login){followers{totalCount} contributionsCollection{totalCommitContributions totalPullRequestContributions totalIssueContributions totalPullRequestReviewContributions contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}} repositories(first:100,after:$cursor,privacy:PUBLIC,isFork:false,ownerAffiliations:[OWNER]){pageInfo{hasNextPage endCursor} nodes{stargazerCount languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}'''; repos=[]; cursor=None
 while True:
  u=gql(query,{'login':login,'cursor':cursor})['user']; r=u['repositories']; repos.extend(r['nodes']);
  if not r['pageInfo']['hasNextPage']: break
  cursor=r['pageInfo']['endCursor']
 render(u,repos)
