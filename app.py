from pathlib import Path
import pandas as pd,streamlit as st
from hospitalguard.generate_data import generate_events
from hospitalguard.train import train,DATA,B
from hospitalguard.engine import assess
st.set_page_config(page_title="HospitalGuard 2.0",page_icon="🛡️",layout="wide")
st.title("🛡️ HospitalGuard 2.0"); st.caption("Risk-adaptive hospital cybersecurity research demo")
st.warning("Synthetic data only. Scores are heuristic, not calibrated probabilities or real clinical access decisions.")
if not DATA.exists(): DATA.parent.mkdir(exist_ok=True); generate_events().to_csv(DATA,index=False)
if not (B/"models"/"rf.joblib").exists(): train()
df=pd.read_csv(DATA); model=st.sidebar.selectbox("Detector",["Random Forest","Isolation Forest","Rule-based"]); res=assess(df,model)
a,b,c,d=st.columns(4); a.metric("Events",len(df)); b.metric("Flagged",(res.decision!="ALLOW").sum()); c.metric("High/Critical",res.risk_level.isin(["HIGH","CRITICAL"]).sum()); d.metric("Hospitals",df.hospital_id.nunique())
t=st.tabs(["Overview","Alerts","Event explorer","Model comparison","Incident simulator"])
with t[0]: st.bar_chart(res.risk_level.value_counts()); st.bar_chart(res.groupby("hospital_id").risk_score.mean())
with t[1]:
 x=res[res.decision!="ALLOW"].sort_values("risk_score",ascending=False); st.dataframe(x[["event_id","hospital_id","staff_role","risk_score","risk_level","decision","explanation"]],use_container_width=True); st.download_button("Export alerts",x.to_csv(index=False),"alerts.csv","text/csv")
with t[2]: st.dataframe(res,use_container_width=True)
with t[3]:
 p=B/"models"/"metrics.json"
 if p.exists():
  m=pd.read_json(p).T; st.dataframe(m[["precision","recall","f1","accuracy"]],use_container_width=True); st.bar_chart(m[["precision","recall","f1"]]); st.caption("Held-out synthetic data only; does not prove real-world performance.")
 if st.button("Retrain and refresh comparison"): train(); st.success("Retrained. Refresh page.")
with t[4]:
 choice=st.selectbox("Scenario",["Bulk export","Off-duty unfamiliar device","Repeated failed logins","Normal access"]); row=df.iloc[[0]].copy(); row["event_id"]="DEMO-LIVE"; row["staff_role"]="doctor"; row["hour"]=11; row["on_duty"]=1; row["assigned_patient"]=1; row["location_confidence"]=.9; row["records_per_session"]=3; row["failed_logins"]=0; row["unusual_device"]=0; row["emergency_access"]=0; row["bulk_export"]=0; row["label"]=1
 if choice=="Bulk export": row["bulk_export"]=1; row["records_per_session"]=30
 elif choice=="Off-duty unfamiliar device": row["hour"]=2; row["on_duty"]=0; row["unusual_device"]=1; row["assigned_patient"]=0
 elif choice=="Repeated failed logins": row["failed_logins"]=7
 if st.button("Analyze incident"):
  z=assess(row,model).iloc[0]; st.metric("Risk level",z.risk_level); st.metric("Heuristic score",f"{z.risk_score:.2f}"); st.write(z.decision); st.write(z.explanation)
st.sidebar.caption("Portfolio demo only • No real patient data")
