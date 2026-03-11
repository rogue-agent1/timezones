#!/usr/bin/env python3
"""timezones - Timezone converter. Zero deps."""
import sys,datetime
ZONES={'utc':0,'est':-5,'cst':-6,'mst':-7,'pst':-8,'gmt':0,'cet':1,'eet':2,'ist':5.5,'jst':9,'aest':10,'nzst':12,'brt':-3,'hkt':8}
def main():
    now=datetime.datetime.utcnow()
    if len(sys.argv)>1 and sys.argv[1]=='convert':
        t=sys.argv[2];src=sys.argv[3].lower();dst=sys.argv[4].lower()
        h,m=map(int,t.split(':'));utc_h=h-ZONES.get(src,0)
        dst_h=(utc_h+ZONES.get(dst,0))%24
        print(f'{t} {src.upper()} = {dst_h:02.0f}:{m:02d} {dst.upper()}')
    else:
        print(f'Current time across zones:')
        for tz,off in sorted(ZONES.items(),key=lambda x:x[1]):
            t=now+datetime.timedelta(hours=off)
            print(f'  {tz.upper():5s} (UTC{off:+.1f}): {t.strftime("%H:%M %Y-%m-%d")}')
if __name__=='__main__':main()
