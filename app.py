import pandas as pd
import numpy as np
import joblib
import shap

model = joblib.load("hiring_model.pkl")


print("Enter Candidate Details:")

age = int(input("Age: "))
gender = int(input("Gender (0 = Female, 1 = Male): "))
education = int(input("Education Level (1=HighSchool, 2=Bachelor, 3=Master, 4=PhD): "))
experience = int(input("Experience Years: "))
previous_companies = int(input("Previous Companies: "))
distance = int(input("Distance From Company (km): "))
interview = int(input("Interview Score (0-100): "))
skill = int(input("Skill Score (0-100): "))
personality = int(input("Personality Score (0-100): "))
strategy = int(input("Recruitment Strategy (0=Referral,1=Online,2=Agency): "))

new_candidate = pd.DataFrame({
    "Age": [age],
    "Gender": [gender],
    "EducationLevel": [education],
    "ExperienceYears": [experience],
    "PreviousCompanies": [previous_companies],
    "DistanceFromCompany": [distance],
    "InterviewScore": [interview],
    "SkillScore": [skill],
    "PersonalityScore": [personality],
    "RecruitmentStrategy": [strategy]
})


prob = model.predict_proba(new_candidate)[0][1]
prob_percent = round(prob * 100, 2)

df = pd.read_csv("recruitment_data.csv")
baseline = df["HiringDecision"].mean()
baseline_percent = round(baseline * 100, 2)

lift = round((prob - baseline) * 100, 2)

threshold = 0.5
margin = round(prob - threshold, 3)

if margin > 0.2:
    confidence = "High"
elif margin > 0:
    confidence = "Moderate"
else:
    confidence = "Low"

X = df.drop("HiringDecision", axis=1)
all_probs = model.predict_proba(X)[:, 1]
percentile = round((all_probs < prob).mean() * 100, 2)


explainer = shap.Explainer(model)
shap_values = explainer(new_candidate)

impact_df = pd.DataFrame({
    "Feature": new_candidate.columns,
    "Impact": shap_values.values[0],
    "AbsImpact": np.abs(shap_values.values[0])
}).sort_values(by="AbsImpact", ascending=False)

top_positive = impact_df[impact_df["Impact"] > 0].head(3)
top_negative = impact_df[impact_df["Impact"] < 0].head(3)


print("\n==============================")
print("AI HIRING ANALYTICAL REPORT")
print("==============================\n")

print(f"Candidate Hire Probability: {prob_percent}%")
print(f"Baseline Hire Rate: {baseline_percent}%")
print(f"Lift Over Baseline: +{lift}%\n")

print(f"Decision Threshold: {threshold}")
print(f"Decision Margin: {margin} ({confidence} Confidence)\n")

print(f"Percentile Rank Among Candidates: {percentile}%\n")

print("Top Positive Drivers:")
for _, row in top_positive.iterrows():
    print(f"- {row['Feature']} ({round(row['Impact'],3)})")

print("\nTop Negative Drivers:")
for _, row in top_negative.iterrows():
    print(f"- {row['Feature']} ({round(row['Impact'],3)})")

print("\n==============================")