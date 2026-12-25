from pathlib import Path
import numpy as np,pandas as pd
OUT=Path(__file__).resolve().parents[1]/"data"/"synthetic_access_events.csv"
def generate_events(n=6000,seed=42):
 r=np.random.default_rng(seed); role=r.choice(["doctor","nurse","lab_tech","pharmacist","admin"],n,p=[.25,.35,.15,.15,.10]); hour=r.integers(0,24,n); duty=((hour>=7)&(hour<=19)).astype(int); assigned=r.binomial(1,.82,n); loc=r.beta(8,2,n); records=r.poisson(3,n)+1; fails=r.poisson(.15,n); device=r.binomial(1,.04,n); emergency=r.binomial(1,.025,n); bulk=r.binomial(1,.015,n)
 incident=(fails>=3)|(records>=12)|(device==1)|((duty==0)&(emergency==0))|(loc<.35)|(bulk==1); label=np.logical_xor(incident,r.random(n)<.035).astype(int)
 return pd.DataFrame({"event_id":[f"EVT-{i:06d}" for i in range(n)],"hospital_id":r.choice(["HOSP-A","HOSP-B","HOSP-C"],n),"staff_role":role,"hour":hour,"on_duty":duty,"assigned_patient":assigned,"location_confidence":loc.round(3),"records_per_session":records,"failed_logins":fails,"unusual_device":device,"emergency_access":emergency,"bulk_export":bulk,"label":label})
if __name__=="__main__": OUT.parent.mkdir(exist_ok=True); generate_events().to_csv(OUT,index=False); print("Generated synthetic events:",OUT)
