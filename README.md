# 🥗 NutriZenith: Powered by Explainable AI

> An AI-powered Personalized Nutrition Assistant built using **IBM watsonx Orchestrate**, **IBM Granite Models**, **Flask**, and **OpenAPI integrations**.

NutriZenith is an intelligent nutrition assistant that delivers personalized meal plans, nutrition recommendations, healthy recipes, and explainable dietary guidance based on user preferences, health goals, and evidence-based nutrition knowledge.

---

# 📌 Project Overview

Maintaining a healthy diet can be challenging because nutritional information is often scattered across multiple sources. NutriZenith bridges this gap by combining Generative AI, IBM watsonx Orchestrate, IBM Granite Models, and trusted nutrition APIs into a single intelligent assistant.

The agent understands user queries, retrieves accurate nutritional information, and generates personalized recommendations while explaining the reasoning behind every suggestion.

---

# 🚀 Features

- ✅ Personalized Meal Planning
- ✅ Nutrition Recommendation System
- ✅ Explainable AI Responses
- ✅ Healthy Recipe Suggestions
- ✅ Food Nutrition Analysis
- ✅ Disease-specific Diet Recommendations
- ✅ BMI, BMR & TDEE Guidance
- ✅ Calorie Estimation
- ✅ Food Alternatives & Healthy Swaps
- ✅ Evidence-based Nutrition Advice
- ✅ Natural Language Conversations
- ✅ IBM watsonx Orchestrate Integration

---

# 🧠 AI Capabilities

NutriZenith can:

- Recommend personalized diets
- Generate meal plans
- Explain nutritional choices
- Suggest healthier food alternatives
- Recommend recipes
- Analyze food nutrition
- Support diabetes-friendly diets
- Recommend heart-healthy meals
- Guide weight loss and muscle gain
- Answer nutrition-related questions

---

# 🏗️ System Architecture

```
User
      │
      ▼
Flask Web Application
      │
      ▼
IBM watsonx Orchestrate
      │
      ├── Behavior
      ├── Knowledge Base
      ├── IBM Granite Model
      └── OpenAPI Tools
              │
              ├── USDA FoodData Central API
              ├── Spoonacular API
              └── API Ninjas Nutrition API
      │
      ▼
Personalized Nutrition Recommendation
      │
      ▼
User Response
```

---

# 🛠️ Technologies Used

### Backend

- Python
- Flask

### AI Platform

- IBM watsonx Orchestrate
- IBM Granite Models

### APIs

- USDA FoodData Central API
- Spoonacular API
- API Ninjas Nutrition API

### Frontend

- HTML5
- CSS3
- JavaScript

### Others

- REST API
- OpenAPI Specification
- Environment Variables (.env)

---

# 📂 Project Structure

```
NutriZenith-Powered-by-Explainable-AI/
│
├── app.py
├── requirements.txt
├── .env
├── README.md
│
└── templates/
      └── index.html
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/CsWithAk/NutriZenith-Powered-by-Explainable-AI.git
```

Move into the project directory

```bash
cd nutrizenith-Powered-by-Explainable-AI
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file and configure:

```env
# ── IBM Cloud / Watsonx.ai Credentials ───────────────────────────────────────
IBM_API_KEY=  # put your watsonx api key here
IBM_PROJECT_ID= #put your project ID here
IBM_URL= # put your IBM cloud here

# ── Model Selection ───────────────────────────────────────────────────────────
MODEL_ID=ibm/granite-4-h-small      # leave it or change as per requirement

# ── Flask Settings ────────────────────────────────────────────────────────────
SECRET_KEY=     # Create a secrete key use uppercase, lowercare
FLASK_DEBUG=false   # leave as it is
PORT=5000       # change if this port is busy
```

Run the application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

# 💬 Example Questions

- Create a 7-day vegetarian meal plan.
- Calculate my BMI.
- Suggest foods rich in protein.
- How many calories are in a banana?
- Recommend diabetic-friendly meals.
- Create a weight-loss diet plan.
- Suggest healthy breakfast recipes.
- Explain why oats are healthy.

---

# 🎯 Project Objectives

- Promote healthy eating habits
- Provide personalized nutrition guidance
- Deliver explainable AI recommendations
- Reduce misinformation about nutrition
- Improve accessibility to nutrition advice

---

# 🔒 Safety

NutriZenith does **not** diagnose diseases or prescribe medications.

Users are encouraged to consult qualified healthcare professionals for medical advice.

---

# 📈 Future Scope

- Voice Assistant
- Food Image Recognition
- Barcode Scanner
- Wearable Device Integration
- Google Fit Integration
- Apple Health Integration
- Multilingual Support
- Nutrition Progress Dashboard
- AI Grocery Shopping Assistant

---

# 👨‍💻 Developer

**Amit Kumar**

B.Tech Computer Science & Engineering

Jagannath University, Jaipur

📧 Email: amitkumarmjl22@gmail.com

🔗 LinkedIn: https://www.linkedin.com/in/cswithak/

💻 GitHub: https://github.com/CsWithAk

---

# 🏆 Built For

IBM SkillsBuild Internship 2026

IBM watsonx Orchestrate Project

AICTE x Edunet Foundation

---

# 📄 License

This project is developed for educational, research, and demonstration purposes.
