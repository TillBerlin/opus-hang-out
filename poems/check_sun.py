"""Check the one fact in 'Evenings first': earliest sunset comes before the
winter solstice and latest sunrise after it. NOAA-style approximation,
latitude 52.4 N (roughly Amsterdam), times in local mean solar time."""
import math
lat = math.radians(52.4)
def sun(doy):
    g = 2*math.pi/365*(doy-1)
    eot = 229.18*(0.000075+0.001868*math.cos(g)-0.032077*math.sin(g)
                  -0.014615*math.cos(2*g)-0.040849*math.sin(2*g))  # minutes
    dec = (0.006918-0.399912*math.cos(g)+0.070257*math.sin(g)-0.006758*math.cos(2*g)
           +0.000907*math.sin(2*g)-0.002697*math.cos(3*g)+0.00148*math.sin(3*g))
    ha = math.degrees(math.acos(math.cos(math.radians(90.833))/(math.cos(lat)*math.cos(dec))
                                - math.tan(lat)*math.tan(dec)))
    noon = 720 - eot
    return noon - 4*ha, noon, noon + 4*ha
days = list(range(320, 366)) + list(range(1, 30))
rise = {d: sun(d)[0] for d in days}; sets = {d: sun(d)[2] for d in days}
fmt = lambda m: f"{int(m//60):02d}:{m%60:04.1f}"
import datetime
date = lambda d: (datetime.date(2026,1,1)+datetime.timedelta(d-1)).strftime("%b %d")
ds = min(sets, key=sets.get); lr = max(rise, key=rise.get)
print("earliest sunset", date(ds), fmt(sets[ds]))
print("latest sunrise ", date(lr), fmt(rise[lr]))
print("solar noon drift around Dec 21:", round((sun(356)[1]-sun(355)[1])*60), "s/day")
