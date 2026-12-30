"""
RoadReady Risk Engine v0.3 — rainfall/wash-off sensitivity analysis.
Synthetic scenarios and parameter values are for software/model testing only.
No coefficient is calibrated to measured road chloride data.
"""
import math, csv
from datetime import datetime, timedelta

START=datetime(2027,3,1)
SCENARIOS=["Cold and dry","Intermittent light rain","Consecutive heavy rain",
           "Freeze-thaw cycles","Late snow then sustained warmth"]
BETA={"Conservative wash-off":0.008,"Middle test value":0.018,"Faster wash-off":0.035}
INITIAL_BURDEN=65.0

def weather_for(name,days=30):
    for h in range(days*24):
        day,hour=divmod(h,24); temp=4.; rain=0.; snow=0.
        if name=="Cold and dry": temp=-5+2*math.sin(hour/24*2*math.pi)
        elif name=="Intermittent light rain":
            temp=5+2*math.sin(hour/24*2*math.pi)
            if day in [4,10,17,23] and 7<=hour<=11: rain=.45
            if day in [5,11,18,24] and 16<=hour<=18: rain=.2
        elif name=="Consecutive heavy rain":
            temp=8+2*math.sin(hour/24*2*math.pi)
            if 8<=day<=11: rain=1.8 if 6<=hour<=18 else .9
        elif name=="Freeze-thaw cycles":
            temp=(-3 if day%2==0 else 5)+2*math.sin(hour/24*2*math.pi)
            if day in [3,7,11,15,19,23,27] and 9<=hour<=12: rain=.5
        elif name=="Late snow then sustained warmth":
            if day<10:
                temp=-2+2*math.sin(hour/24*2*math.pi)
                if day in [7,8] and 5<=hour<=16: snow=.7
            else:
                temp=8+2*math.sin(hour/24*2*math.pi)
                if 12<=day<=14 and 6<=hour<=17: rain=1.2
        yield day+1,hour,temp,rain,snow

def category(s):
    return "High" if s>=70 else "Elevated" if s>=40 else "Improving" if s>=20 else "Low"

def intensity_factor(mm_h):
    return 0 if mm_h<=0 else .35 if mm_h<.5 else .70 if mm_h<2 else 1.

def simulate(name,beta):
    burden=INITIAL_BURDEN
    for day,hour,temp,rain,snow in weather_for(name):
        # Snowfall is not counted as wash-off. Melt is currently omitted pending
        # measured/validated surface-melt and runoff treatment.
        freeze=.10 if temp<=0 else 1.
        effective=rain*intensity_factor(rain)*freeze
        removal=1-math.exp(-beta*effective)
        burden=max(0,min(100,burden*(1-removal)))
        yield day,hour,temp,rain,snow,effective,burden,category(burden)

def main():
    with open("roadready_v0_3_hourly_sensitivity.csv","w",newline="") as f:
        fields=["scenario","parameter_set","beta","day","hour","temperature_c","rain_mm","snow_mm","effective_washoff_mm","burden_index","risk_category"]
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
        for name in SCENARIOS:
            for label,beta in BETA.items():
                for day,hour,temp,rain,snow,effective,burden,cat in simulate(name,beta):
                    w.writerow(dict(zip(fields,[name,label,beta,day,hour,temp,rain,snow,effective,round(burden,3),cat])))
if __name__=="__main__": main()
