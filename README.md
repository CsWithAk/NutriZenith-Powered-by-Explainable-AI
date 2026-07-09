# 🥗 AI-Powered Nutrition Agent
### IBM Watsonx.ai × Granite Models × Flask

> A fully-featured, responsive AI nutrition web application powered by **IBM Granite** foundation models on Watsonx.ai. Features a conversational chat interface, nutrition dashboard, meal planner, food analyzer, BMI calculator, and family diet planner — all with an easily customizable agent personality.

---

## ✨ Features

| Feature | Description |
|---|---|
| 💬 **AI Chat** | Conversational nutrition coach powered by Granite |
| 📊 **Dashboard** | BMI calculator, TDEE calculator, macro breakdown |
| 🍱 **Meal Planner** | AI-generated 1/3/7-day personalized meal plans |
| 🔬 **Food Analyzer** | Nutritional breakdown of any meal or dish |
| 👨‍👩‍👧 **Family Planner** | Individual plans for every family member |
| 👤 **Profile** | Persistent user profile for personalized advice |
| 🌙 **Dark Mode** | System-aware and manually togglable |
| 📱 **Mobile First** | Fully responsive with bottom navigation |
| 🇮🇳 **Indian Food Focus** | Configurable Indian cuisine prioritization |
| ⚙️ **Agent Instructions** | Single-section code config — no prompt engineering needed |

---

## 🗂️ Project Structure

```
nutrition-agent/
│
├── app.py                  # Flask backend + AGENT_INSTRUCTIONS
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
├── .gitignore              # Excludes .env and cache files
│
└── templates/
    └── index.html          # Full responsive frontend (Bootstrap 5)
```

---

## 🚀 Quick Start

### Step 1 — Clone & Enter Directory

```bash
git clone <your-repo-url>
cd nutrition-agent
```

### Step 2 — Create Virtual Environment

```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Configure Environment

Copy the example file and fill in your credentials:

```bash
# Windows
copy .env.example .env

# macOS / Linux
cp .env.example .env
```

Edit `.env`:

```env
IBM_API_KEY=your_ibm_cloud_api_key_here
IBM_PROJECT_ID=your_watsonx_project_id_here
IBM_URL=https://us-south.ml.cloud.ibm.com
MODEL_ID=ibm/granite-13b-instruct-v2
SECRET_KEY=change-me-to-something-long-and-random
FLASK_DEBUG=true
PORT=5000
```

### Step 5 — Run the Application

```bash
python app.py
```

Open your browser → **http://localhost:5000**

---

## 🔑 Getting IBM Cloud Credentials

### IBM Cloud API Key
1. Go to [IBM Cloud → IAM → API Keys](https://cloud.ibm.com/iam/apikeys)
2. Click **Create an IBM Cloud API key**
3. Copy and paste into `IBM_API_KEY`

### Watsonx.ai Project ID
1. Go to [Watsonx.ai](https://dataplatform.cloud.ibm.com/wx/)
2. Open (or create) a project
3. Go to **Manage → General** tab
4. Copy the **Project ID** → paste into `IBM_PROJECT_ID`

### Supported Granite Models
| Model ID | Description |
|---|---|
| `ibm/granite-13b-instruct-v2` | ✅ Recommended — best instruction following |
| `ibm/granite-3-8b-instruct` | ⚡ Faster, lower cost |
| `ibm/granite-20b-multilingual` | 🌍 Multilingual support |

---

## ⚙️ Customizing the Agent (AGENT_INSTRUCTIONS)

The top of `app.py` contains a clearly marked **AGENT_INSTRUCTIONS** section. Edit these variables to completely change the agent's behavior — no prompt engineering required:

```python
AGENT_NAME          = "NutriBot"
AGENT_TONE          = "friendly"          # professional | friendly | motivational | clinical
DIET_SPECIALIZATION = "balanced"          # balanced | vegetarian | vegan | keto | diabetic
                                          # weight-loss | muscle-gain | indian-traditional
LANGUAGE_STYLE      = "simple"            # simple | detailed | scientific
SAFETY_LEVEL        = "moderate"          # strict | moderate | relaxed
INDIAN_FOOD_FOCUS   = True                # True = prioritize Indian cuisine
CALORIE_UNIT        = "kcal"              # kcal | kJ
MAX_MEAL_PLANS      = 3                   # 1–5 meal plan variations
```

### Safety Rules (add/remove as needed)

```python
SAFETY_RULES = [
    "Never recommend stopping prescribed medications.",
    "Always advise consulting a registered dietitian for medical conditions.",
    "Do not promote extreme calorie restriction below 1200 kcal/day.",
    ...
]
```

### Indian Food Preferences

```python
PREFERRED_INDIAN_FOODS = [
    "Dal (lentils)", "Roti/Chapati", "Brown rice", "Paneer", ...
]
```

---

## 🌐 API Reference

All endpoints accept/return JSON.

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Serve frontend |
| `POST` | `/api/chat` | Chat with the Nutrition Agent |
| `POST` | `/api/bmi` | Calculate BMI |
| `POST` | `/api/calories` | Calculate TDEE & macros |
| `POST` | `/api/meal-plan` | Generate a meal plan |
| `POST` | `/api/analyze-food` | Analyze food nutrition |
| `POST` | `/api/family-plan` | Generate family nutrition plan |
| `GET` | `/api/config` | Get agent configuration |
| `GET` | `/api/health` | Health check |

### Example: Chat Request

```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Give me a healthy Indian breakfast for weight loss",
    "history": [],
    "profile": {"age": 30, "weight": 80, "height": 175, "goal": "Weight loss"}
  }'
```

### Example: Meal Plan Request

```bash
curl -X POST http://localhost:5000/api/meal-plan \
  -H "Content-Type: application/json" \
  -d '{
    "goal": "weight loss",
    "calories": 1800,
    "diet": "vegetarian",
    "duration": "7 days",
    "preferences": "no garlic"
  }'
```

---

## 🐳 Docker Deployment

### Dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]
```

### Build & Run

```bash
docker build -t nutrition-agent .
docker run -p 5000:5000 --env-file .env nutrition-agent
```

---

## ☁️ Cloud Deployment

### Deploy to IBM Code Engine

```bash
# Install IBM Cloud CLI + Code Engine plugin
ibmcloud login
ibmcloud ce project create --name nutrition-agent

# Deploy
ibmcloud ce application create \
  --name nutrition-agent \
  --image docker.io/youruser/nutrition-agent \
  --env-from-secret nutrition-secrets \
  --port 5000
```

### Deploy to Heroku

```bash
# Create Procfile
echo "web: gunicorn app:app" > Procfile

heroku create your-nutrition-agent
heroku config:set IBM_API_KEY=xxx IBM_PROJECT_ID=yyy
git push heroku main
```

### Deploy to Render / Railway

1. Connect your GitHub repository
2. Set environment variables (IBM_API_KEY, IBM_PROJECT_ID, etc.)
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`

---

## 🛡️ Security Best Practices

- ✅ API keys stored in `.env` — never in code
- ✅ `.env` added to `.gitignore` — never committed
- ✅ Use `.env.example` for sharing configuration structure
- ✅ Set a strong `SECRET_KEY` in production
- ✅ Set `FLASK_DEBUG=false` in production
- ✅ Use HTTPS in production (reverse proxy with nginx/Caddy)

---

## 🧪 Development Tips

```bash
# Enable hot-reload during development
FLASK_DEBUG=true python app.py

# Test API health
curl http://localhost:5000/api/health

# Check agent config
curl http://localhost:5000/api/config
```

---

## 📦 Dependencies

| Package | Version | Purpose |
|---|---|---|
| `flask` | ≥2.3 | Web framework |
| `flask-cors` | ≥4.0 | Cross-origin support |
| `python-dotenv` | ≥1.0 | `.env` file loading |
| `ibm-watsonx-ai` | ≥0.2.6 | Granite model inference |
| `gunicorn` | ≥21.2 | Production WSGI server |

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

<div align="center">
  Made with ❤️ using IBM Watsonx.ai & Granite Models
</div>
