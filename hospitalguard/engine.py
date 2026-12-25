from pathlib import Path
import joblib
from .features import matrix,validate
from .train import rules
B=Path(__file__).resolve().parents[1]
def explain(r):
 s=[]
 if r.failed_logins>=3:s.append("Repeated failed logins")
 if r.records_per_session>=12:s.append("High-volume record access")
 if r.unusual_device:s.append("Unusual device")
 if not r.on_duty and not r.emergency_access:s.append("Off-duty access")
 if r.location_confidence<.35:s.append("Low-confidence location")
 if r.bulk_export:s.append("Bulk export")
 if not r.assigned_patient and r.staff_role in ("doctor","nurse"):s.append("No patient assignment")
 return s or ["No direct rule trigger"]
def assess(df,model="Random Forest"):
 validate(df); out=df.copy(); rule=rules(df)
 if model=="Rule-based": score=rule.astype(float)
 else:
  f="rf.joblib" if model=="Random Forest" else "iso.joblib"; b=joblib.load(B/"models"/f); X=matrix(df).reindex(columns=b["columns"],fill_value=0)
  score=b["model"].predict_proba(X)[:,1] if model=="Random Forest" else (-b["model"].score_samples(X)-(-b["model"].score_samples(X)).min())/((-b["model"].score_samples(X)).max()-(-b["model"].score_samples(X)).min()+1e-9)
 out["risk_score"]=(.65*score+.35*rule).clip(0,1); out["risk_level"]=out.risk_score.apply(lambda x:"CRITICAL" if x>=.85 else "HIGH" if x>=.65 else "MEDIUM" if x>=.35 else "LOW"); out["decision"]=out.risk_level.apply(lambda x:"DENY / REVIEW" if x=="CRITICAL" else "STEP-UP VERIFICATION" if x in ("HIGH","MEDIUM") else "ALLOW"); out["explanation"]=out.apply(lambda r:"; ".join(explain(r)),axis=1); return out
