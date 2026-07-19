# 🤖 SmartHireX-AI
### AI-Powered Hiring Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange)
![SHAP](https://img.shields.io/badge/Explainable%20AI-SHAP-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

SmartHireX-AI is an intelligent hiring prediction system that leverages Machine Learning and Explainable AI (XAI) to predict the probability of hiring a candidate based on recruitment data. The platform not only provides prediction scores but also explains the factors influencing the hiring decision using SHAP (SHapley Additive Explanations).

---

## 📌 Overview

Recruitment decisions often involve evaluating multiple candidate attributes such as education, experience, interview performance, and skills. SmartHireX-AI analyzes these factors to generate a hiring probability while providing transparent explanations behind every prediction.

This project demonstrates the practical application of Machine Learning in Human Resources (HR) Analytics and Explainable AI.

---

## ✨ Features

- 🎯 Predict candidate hiring probability
- 📊 Baseline hiring rate comparison
- 📈 Candidate percentile ranking
- 🔍 Explainable AI using SHAP
- 📉 Top positive and negative hiring factors
- ⚡ Fast prediction using a trained ML model
- 🧠 Confidence score for predictions
- 📄 Analytical hiring report generation

---

## 🖼️ Project Workflow

```text
Candidate Details
        │
        ▼
Data Preprocessing
        │
        ▼
Machine Learning Model
        │
        ▼
Probability Prediction
        │
        ▼
SHAP Explainability
        │
        ▼
Hiring Analytical Report
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Pandas | Data Processing |
| NumPy | Numerical Computing |
| Scikit-learn | Machine Learning |
| SHAP | Explainable AI |
| Joblib | Model Serialization |

---

## 📂 Project Structure

```
SmartHireX-AI/
│
├── app.py
├── hiring_model.pkl
├── recruitment_data.csv
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── screenshots/
│   ├── output.png
│   └── prediction.png
│
└── assets/
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/SmartHireX-AI.git
```

Move into the project directory

```bash
cd SmartHireX-AI
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the project

```bash
python app.py
```

---

## 📊 Input Parameters

The model predicts hiring probability using:

- Age
- Gender
- Education Level
- Years of Experience
- Previous Companies
- Distance From Company
- Interview Score
- Skill Score
- Personality Score
- Recruitment Strategy

---

## 📈 Sample Output

```
AI HIRING ANALYTICAL REPORT

Candidate Hire Probability: 87.45%

Baseline Hire Rate: 48.12%

Lift Over Baseline: +39.33%

Decision Confidence: High

Percentile Rank: 96.2%

Top Positive Drivers
✔ Interview Score
✔ Skill Score
✔ Experience Years

Top Negative Drivers
✘ Distance From Company
✘ Previous Companies
```

---

## 🚀 Future Enhancements

- Flask Web Dashboard
- User Authentication
- Interactive Data Visualizations
- PDF Report Export
- REST API using FastAPI
- MySQL Database Integration
- Recruiter Dashboard
- Candidate Profile Management
- Resume Parsing
- LLM-powered Hiring Assistant
- Cloud Deployment (Render / AWS / Azure)

---

## 🎯 Applications

- HR Analytics
- Recruitment Intelligence
- Talent Acquisition
- Candidate Evaluation
- Explainable AI Research
- Data Science Portfolio

---

## 📸 Screenshots

Add screenshots of your project inside the **screenshots/** folder.

Example:

```
screenshots/
    prediction.png
    dashboard.png
    report.png
```

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new feature branch
3. Commit your changes
4. Open a Pull Request

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Ganesh Ingale**

- 💼 LinkedIn: https://linkedin.com/in/ganesh-ingale-engineer
- 💻 GitHub: https://github.com/ganeshingale96

---

## ⭐ Support

If you found this project helpful,

⭐ Star this repository

🍴 Fork it

🛠️ Contribute

---

## 📬 Feedback

Suggestions and improvements are always welcome.

Feel free to open an issue or submit a pull request.

---

### 🌟 "Making hiring decisions smarter with Machine Learning and Explainable AI."
