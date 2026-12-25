import pandas as pd
N=["hour","on_duty","assigned_patient","location_confidence","records_per_session","failed_logins","unusual_device","emergency_access","bulk_export"]
def validate(df):
 missing=set(N+["staff_role","label"])-set(df.columns)
 if missing: raise ValueError("Missing columns: "+str(missing))
 if df[N].isna().any().any(): raise ValueError("Missing feature values")
def matrix(df):
 validate(df); return pd.get_dummies(df[N+["staff_role"]],columns=["staff_role"],dtype=int)
