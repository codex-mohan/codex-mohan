"""Render the profile owner's year-to-date GitHub activity through yesterday (UTC)."""
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import json
import os
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
DARK = (ROOT / 'assets' / 'source.svg').read_text(encoding='utf-8')
MONO = '#eeeeee' in DARK.lower()
BG, BORDER, INK = ('#111111', '#747474', '#ededed') if MONO else ('#191819', '#9B776E', '#F8E9DD')
LEVELS = ['#262626', '#626262', '#919191', '#bdbdbd', '#eeeeee'] if MONO else ['#302829', '#674744', '#a56760', '#df9383', '#ffd4a9']


def fetch(fields):
    query = 'query($login:String!){user(login:$login){' + fields + '}}'
    payload = json.dumps({'query':query, 'variables':{'login':os.environ['PROFILE_LOGIN']}})
    request = urllib.request.Request('https://api.github.com/graphql', data=payload.encode(), headers={
        'Authorization':'Bearer ' + os.environ['GH_TOKEN'], 'Content-Type':'application/json',
        'User-Agent':'profile-activity'})
    with urllib.request.urlopen(request, timeout=60) as response:
        result = json.load(response)
    if result.get('errors') or not result.get('data', {}).get('user'):
        raise RuntimeError('GitHub did not return complete profile data')
    return result['data']['user']


def collection(start, end):
    return f'contributionsCollection(from:"{start}T00:00:00Z",to:"{end}T23:59:59Z")'


def metrics(days, end):
    active = set(d for d,n in days.items() if n)
    longest = run = 0
    for day in sorted(days):
        run = run + 1 if day in active else 0
        longest = max(longest, run)
    streak = 0
    while end - timedelta(days=streak) in active:
        streak += 1
    return len(active), streak, longest


def render(days, end, commits=None, prs=None, issues=None):
    start = min(days)
    active, streak, longest = metrics(days, end)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 670 260"><title>GitHub activity through {end}</title>',
           f'<rect x="0.5" y="0.5" width="669" height="259" fill="{BG}" stroke="{BORDER}"/>']
    def label(x,y,value,size=13):
        svg.append(f'<text x="{x}" y="{y}" fill="{INK}" font-family="monospace" font-size="{size}">{value}</text>')
    label(18,27,'GITHUB ACTIVITY',17)
    label(325,27,f'{start} to {end} UTC')
    offset = start.weekday()
    for i,day in enumerate(sorted(days)):
        week, row = divmod(i+offset,7)
        count = days[day]
        level = sum(count >= threshold for threshold in [1,3,6,10])
        svg.append(f'<rect x="{18+week*12}" y="{43+row*10}" width="9" height="8" fill="{LEVELS[level]}"><title>{day}: {count} contributions</title></rect>')
    label(18,132,'Daily contributions     0 / 1-2 / 3-5 / 6-9 / 10+')
    values = [('Contributions',sum(days.values())),('Active days',active),('Active streak',streak),('Best streak',longest),
              ('Commit days',sum(n>0 for n in commits.values()) if commits is not None else None),
              ('Commits',sum(commits.values()) if commits is not None else None),('PRs opened',prs),('Issues opened',issues)]
    for i,(name,value) in enumerate(values):
        x,y = 18+i%4*164,158+i//4*54
        label(x,y,name)
        label(x,y+22,'—' if value is None else value,20)
    svg.append('</svg>')
    (ROOT/'assets'/'activity.svg').write_text(''.join(svg),encoding='utf8')


if __name__ == '__main__':
    end = datetime.now(timezone.utc).date()-timedelta(days=1)
    start = date(end.year,1,1)
    dates = [start+timedelta(days=i) for i in range((end-start).days+1)]
    summary = fetch('summary:'+collection(start,end)+'{totalPullRequestContributions totalIssueContributions contributionCalendar{weeks{contributionDays{date contributionCount}}}}')['summary']
    calendar = {date.fromisoformat(d['date']):d['contributionCount'] for w in summary['contributionCalendar']['weeks'] for d in w['contributionDays']}
    days = {d:calendar[d] for d in dates}
    commits = {}
    for i in range(0,len(dates),24):
        batch = dates[i:i+24]
        data = fetch(' '.join(f'd{j}:'+collection(d,d)+'{totalCommitContributions}' for j,d in enumerate(batch)))
        commits.update({d:data[f'd{j}']['totalCommitContributions'] for j,d in enumerate(batch)})
    render(days,end,commits,summary['totalPullRequestContributions'],summary['totalIssueContributions'])

