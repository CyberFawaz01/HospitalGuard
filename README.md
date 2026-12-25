# HospitalGuard 2.0
A synthetic-data hospital cybersecurity dashboard comparing rule-based detection, Isolation Forest and Random Forest. Includes risk bands, alert explanations, model comparison, CSV export and an interactive incident simulator.

Run (Windows, Python 3.9):
```cmd
pip install -r requirements.txt
python -m hospitalguard.generate_data
python -m hospitalguard.train
streamlit run app.py
```
All events are synthetic. Metrics only measure patterns in this simulator, not real-world threat detection. Never use this demo to make production hospital access decisions.
