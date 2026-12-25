#!/usr/bin/env python3
"""World calendar for the story: real Gregorian calendar, moon, sun, UK holidays, canon events.
GM-only output. Usage:
  worldcal.py YYYY-MM-DD            full day brief (sky, holidays, birthdays, canon events near it)
  worldcal.py --header YYYY-MM-DD   one Thai header line for a story turn (no spoilers)
  worldcal.py --month YYYY-MM       month grid with moon phases and events
  worldcal.py --next YYYY-MM-DD N   canon events in the next N days
  worldcal.py --moons YYYY          full and new moons of a year (UK time)
"""
import sys, json, math, datetime as dt, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
LORE = R / 'lore'
UTC = dt.timezone.utc
PLACES = {'Hogwarts': (57.1, -4.7), 'London': (51.5, -0.13)}  # Hogwarts: Scottish Highlands, exact spot is our ruling
TH_D = ['จันทร์','อังคาร','พุธ','พฤหัสบดี','ศุกร์','เสาร์','อาทิตย์']
TH_M = ['มกราคม','กุมภาพันธ์','มีนาคม','เมษายน','พฤษภาคม','มิถุนายน','กรกฎาคม','สิงหาคม','กันยายน','ตุลาคม','พฤศจิกายน','ธันวาคม']

def bst(t):
    """UK offset in hours at UTC datetime t (rules in force 1981-1998)."""
    y = t.year
    a = dt.date(y, 3, 31); a -= dt.timedelta((a.weekday() + 1) % 7)
    b = dt.date(y, 10, 31 if y >= 1996 else 28)
    b -= dt.timedelta((b.weekday() + 1) % 7)          # 1990-1995: first Sunday on or after 22 Oct (tz database)
    s = dt.datetime(y, a.month, a.day, 1, tzinfo=UTC); e = dt.datetime(y, b.month, b.day, 1, tzinfo=UTC)
    return 1 if s <= t < e else 0

def uk(t): return t + dt.timedelta(hours=bst(t))

def easter(y):
    a=y%19; b,c=divmod(y,100); d,e=divmod(b,4); f=(b+8)//25; g=(b-f+1)//3
    h=(19*a+b-d-g+15)%30; i,k=divmod(c,4); l=(32+2*e+2*i-h-k)%7; m=(a+11*h+22*l)//451
    mo,da=divmod(h+l-7*m+114,31); return dt.date(y,mo,da+1)

def moon_phase(k):
    """Meeus ch. 49: UTC time of new (k int) or full (k+.5) moon, error of a few minutes."""
    T=k/1236.85; r=math.radians
    J=2451550.09766+29.530588861*k+.00015437*T*T
    E=1-.002516*T; M=r(2.5534+29.1053567*k); P=r(201.5643+385.81693528*k+.0107582*T*T)
    F=r(160.7108+390.67050284*k-.0016118*T*T); O=r(124.7746-1.56375588*k); s=math.sin
    full = abs(k%1-.5)<.01
    c=(-.40614,.17302,.01614,.01043,.00734,-.00515,.00209) if full else (-.4072,.17241,.01608,.01039,.00739,-.00514,.00208)
    J+=c[0]*s(P)+c[1]*E*s(M)+c[2]*s(2*P)+c[3]*s(2*F)+c[4]*E*s(P-M)+c[5]*E*s(P+M)+c[6]*E*E*s(2*M)
    J+=-.00111*s(P-2*F)-.00057*s(P+2*F)+.00056*E*s(2*P+M)-.00042*s(3*P)+.00042*E*s(M+2*F)+.00038*E*s(M-2*F)-.00024*E*s(2*P-M)-.00017*s(O)
    J+=.000325*s(r(299.77+.107408*k-.009173*T*T))
    dT=56.86+(k-(-111))*0.055 if k<0 else 63.8                 # TT-UTC, about 57-64 s in the 1990s
    return dt.datetime(2000,1,1,12,tzinfo=UTC)+dt.timedelta(days=J-2451545-dT/86400)

def moons(y):
    k0=int((y-2000)*12.3685)-2; out=[]
    for i in range(32):
        k=k0+i/2; t=uk(moon_phase(k))
        if t.year==y: out.append((t,'full' if k%1 else 'new'))
    return out

def moon_on(d):
    ev=sorted(moons(d.year-1)+moons(d.year)+moons(d.year+1))
    noon=dt.datetime(d.year,d.month,d.day,21,tzinfo=UTC)
    last=[t for t,p in ev if p=='new' and t<=noon][-1]
    for t,p in ev:
        if t.date()==d: return f"{p} moon at {t:%H:%M}"
    age=(noon-last).total_seconds()/86400; full=[t for t,p in ev if p=='full' and t>last][0]
    lit=round((1-math.cos(2*math.pi*age/29.53))/2*100)
    return f"{'waxing' if noon<full else 'waning'}, {lit}% lit, age {age:.0f} d"

def sun(d,place):
    lat,lon=PLACES[place]; n=(d-dt.date(2000,1,1)).days
    res=[]
    for sign in (-1,1):
        J=n-lon/360
        for _ in range(3):
            g=math.radians((357.5291+.98560028*J)%360)
            L=math.radians((280.459+.98564736*J+1.915*math.sin(g)+.02*math.sin(2*g))%360)
            dec=math.asin(math.sin(math.radians(23.44))*math.sin(L))
            eq=-1.915*math.sin(g)-.02*math.sin(2*g)+2.466*math.sin(2*L)-.053*math.sin(4*L)
            ch=(math.sin(math.radians(-.833))-math.sin(math.radians(lat))*math.sin(dec))/(math.cos(math.radians(lat))*math.cos(dec))
            H=math.degrees(math.acos(max(-1,min(1,ch))))
            J=n+(-lon-eq+sign*H)/360
        res.append(uk(dt.datetime(2000,1,1,12,tzinfo=UTC)+dt.timedelta(days=J)))
    return res

def holidays(y):
    e=easter(y); D=dt.date; day=dt.timedelta
    def mon(m,last=False):
        if last:
            x=D(y,m,31); return x-day(x.weekday())
        x=D(y,m,1); return x+day((-x.weekday())%7)
    h={D(y,2,14):"Valentine's Day",e-day(47):'Shrove Tuesday',e-day(2):'Good Friday',e:'Easter Sunday',e+day(1):'Easter Monday (England)',
       mon(5):'May Day bank holiday',mon(5,True):'Spring bank holiday',mon(8,True):'August bank holiday (England)',
       D(y,10,31):'Halloween',D(y,11,5):'Bonfire Night',D(y,12,24):'Christmas Eve',D(y,12,25):'Christmas Day',D(y,12,26):'Boxing Day',
       D(y,12,31):'Hogmanay',D(y,1,1):"New Year's Day",D(y,1,25):'Burns Night',D(y,11,30):"St Andrew's Day"}
    if y==1995: h.pop(mon(5),None); h[D(1995,5,8)]='VE Day bank holiday'
    return h

def load(n):
    p=LORE/n
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []

def events(a,b):
    out=[]
    for f,tag in (('canon-events.json','canon'),('real-world.json','real'),('story-events.json','STORY')):
        for x in load(f):
            try: s=dt.date.fromisoformat(x['date']); e=dt.date.fromisoformat(x['end']) if x.get('end') else s
            except (ValueError,TypeError): continue
            if s<=b and e>=a: out.append((s,tag,x))
    return sorted(out,key=lambda t:(t[0],t[1]))

def show(ev):
    for s,tag,x in ev:
        hid='' if tag!='canon' or x.get('public') else ' [HIDDEN]'
        wk=x.get('weekday_in_book'); wk=f' (book says {wk})' if wk and wk!=s.strftime('%A') else ''
        print(f"  {s} {s:%a} {tag}{hid}: {x['text']}{wk} [{x.get('precision','')}; {x.get('source','')[:60]}]")

def main(v):
    if not v or v[0] in('-h','--help'): print(__doc__); return
    P=dt.date.fromisoformat
    if v[0]=='--header':
        d=P(v[1]); m=moon_on(d); print(f"🗓️ วัน{TH_D[d.weekday()]}ที่ {d.day} {TH_M[d.month-1]} {d.year}"+(' · คืนเดือนเพ็ญ' if 'full' in m else '')); return
    if v[0]=='--moons':
        for t,p in moons(int(v[1])): print(f"{t:%Y-%m-%d %a %H:%M} {p}")
        return
    if v[0]=='--next':
        d=P(v[1]); show(events(d,d+dt.timedelta(int(v[2])))); return
    if v[0]=='--month':
        y,m=map(int,v[1].split('-')); a=dt.date(y,m,1); b=(a+dt.timedelta(31)).replace(day=1)-dt.timedelta(1)
        h=holidays(y); d=a
        while d<=b:
            p=moon_on(d); x=[h[d]] if d in h else []
            if 'moon at' in p: x.append(p)
            print(f"{d} {d:%a} "+'; '.join(x)); d+=dt.timedelta(1)
        show(events(a,b)); return
    d=P(v[0]); print(f"{d:%A %d %B %Y} | moon: {moon_on(d)}")
    for p in PLACES:
        r,s=sun(d,p); print(f"  {p}: sunrise {r:%H:%M}, sunset {s:%H:%M}")
    if d in holidays(d.year): print('  holiday:',holidays(d.year)[d])
    for b in load('birthdays.json'):
        q=b['date']
        if q[-5:]==f'{d:%m-%d}': print('  birthday:',b['name'],f"turns {d.year-int(q[:4])}" if q[0]!='-' else '')
    print('EVENTS (yesterday to 7 days ahead):'); show(events(d-dt.timedelta(1),d+dt.timedelta(7)))
if __name__=='__main__': main(sys.argv[1:])
