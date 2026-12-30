# Network Intrusion Detection System (NIDS)

A machine-learning intrusion detection tool built by Aarya Patil, aspiring SOC Analyst.
It reads a CSV of network traffic flows and predicts whether each flow is Normal or an Attack, with confidence and the predicted attack type. All predicted attacks are saved to alerts.csv for SOC triage.

## Dataset
UNSW-NB15 from Kaggle: https://www.kaggle.com/datasets/mrwellsdavid/unsw-nb15
Created in the Cyber Range Lab of the Australian Centre for Cyber Security (ACCS).
- Training records: 175,341 (119,341 attack, 56,000 normal)
- Testing records: 82,332
- Attack types: Generic, Exploits, Fuzzers, DoS, Reconnaissance, Analysis, Backdoor, Shellcode, Worms
- Raw dataset files are kept local and are not uploaded to this repo.

## Models
Two HistGradientBoosting models (scikit-learn), 194 features after one-hot encoding proto, service and state:
1. Binary model: Normal vs Attack
2. Attack-type model: predicts the attack category

A Random Forest baseline was also compared (87.19 percent) and the better model was kept.

## Results on the unseen test set (82,332 records)
- Binary test accuracy: 87.48 percent
- Attacks caught: 44,665 of 45,332 (attack recall 0.99)
- Attacks missed: 667
- False alarms: 9,637 normal flows flagged as attack
- Attack-type accuracy: 75.44 percent (rare types like Worms and Analysis are weaker because they have very few examples)

## How to run
pip install -r requirements.txt
python3 explore.py
python3 train_model.py
python3 train_attack_type.py
python3 detect.py data/test.csv

detect.py prints a SOC-style report and saves all predicted attacks, sorted by confidence, to alerts.csv.

## Tech stack
Python, pandas, scikit-learn, HistGradientBoosting

## What I learned
- Comparing models honestly instead of reporting the first result
- In a SOC, attack recall and false alarms matter as much as accuracy
- Rare attack classes are hard to learn from few examples
- Keeping raw datasets out of GitHub with .gitignore

## Author
Aarya Patil - Aspiring SOC Analyst
GitHub: https://github.com/aaryap1015-alt
LinkedIn: https://www.linkedin.com/in/aarya-patil-930080380/
