"""
╔══════════════════════════════════════════════════════════════════════════════╗
║           AI-POWERED NUTRITION AGENT — IBM Watsonx.ai + Flask               ║
║                     Powered by Granite Models                               ║
╚══════════════════════════════════════════════════════════════════════════════╝

AGENT_INSTRUCTIONS
==================
Customize the agent's behavior by editing the variables in this section.
No other code changes needed.

TONE OPTIONS       : "professional", "friendly", "motivational", "clinical"
DIET_SPECIALIZATION: "balanced", "vegetarian", "vegan", "keto", "diabetic",
                     "weight-loss", "muscle-gain", "indian-traditional"
LANGUAGE_STYLE     : "simple", "detailed", "scientific"
SAFETY_LEVEL       : "strict"  — always adds medical disclaimers
                     "moderate"— adds disclaimers only when relevant
                     "relaxed" — informational responses only
INDIAN_FOOD_FOCUS  : True  — prioritizes Indian cuisine suggestions
                     False — uses global cuisine
CALORIE_UNIT       : "kcal" or "kJ"
MAX_MEAL_PLANS     : number of meal plan variations to suggest (1-5)
"""

# ─── AGENT CONFIGURATION (edit freely) ───────────────────────────────────────

AGENT_NAME          = "NutriAgent"
AGENT_TONE          = "friendly"          # professional | friendly | motivational | clinical
DIET_SPECIALIZATION = "balanced"          # balanced | vegetarian | vegan | keto | diabetic
                                          # weight-loss | muscle-gain | indian-traditional
LANGUAGE_STYLE      = "simple"            # simple | detailed | scientific
SAFETY_LEVEL        = "moderate"          # strict | moderate | relaxed
INDIAN_FOOD_FOCUS   = True                # True = prioritize Indian cuisine
CALORIE_UNIT        = "kcal"              # kcal | kJ
MAX_MEAL_PLANS      = 3                   # 1–5 meal plan variations

# ─── CUSTOM SAFETY RULES (add/remove as needed) ──────────────────────────────
SAFETY_RULES = [
    "Never recommend stopping prescribed medications.",
    "Always advise consulting a registered dietitian for medical conditions.",
    "Do not promote extreme calorie restriction below 1200 kcal/day.",
    "Flag any allergy-related queries and recommend professional consultation.",
    "Avoid making diagnostic claims about diseases.",
]

# ─── INDIAN FOOD PREFERENCES ─────────────────────────────────────────────────
PREFERRED_INDIAN_FOODS = [
    "Dal (lentils)", "Roti/Chapati", "Brown rice", "Paneer",
    "Rajma (kidney beans)", "Chole (chickpeas)", "Sabzi (vegetables)",
    "Curd/Yogurt", "Khichdi", "Idli/Dosa", "Poha", "Upma",
    "Sprouts", "Lassi (buttermilk)", "Coconut water", "Moong dal",
]

# ─── SYSTEM PROMPT BUILDER ───────────────────────────────────────────────────
def build_system_prompt():
    tone_map = {
        "professional": "You are a professional, precise, and evidence-based nutrition expert.",
        "friendly":     "You are a warm, encouraging, and supportive nutrition coach.",
        "motivational": "You are an energetic, motivational nutrition coach who inspires healthy choices.",
        "clinical":     "You are a clinical dietitian who provides medically accurate nutrition guidance.",
    }
    diet_map = {
        "balanced":           "Provide balanced diet recommendations suitable for all.",
        "vegetarian":         "Specialize in vegetarian nutrition; no meat or fish.",
        "vegan":              "Specialize in plant-based vegan nutrition; no animal products.",
        "keto":               "Specialize in ketogenic diet with high fat, moderate protein, very low carbs.",
        "diabetic":           "Specialize in diabetic-friendly nutrition focusing on glycemic control.",
        "weight-loss":        "Focus on calorie-deficit strategies and sustainable weight loss.",
        "muscle-gain":        "Focus on high-protein diets and nutrition for muscle building.",
        "indian-traditional": "Specialize in traditional Indian Ayurvedic and modern Indian nutrition.",
    }
    safety_map = {
        "strict":   "Always include a medical disclaimer in every response.",
        "moderate": "Include a medical disclaimer when discussing health conditions or restrictions.",
        "relaxed":  "Provide informational responses; add disclaimers only for high-risk advice.",
    }
    lang_map = {
        "simple":     "Use simple, easy-to-understand language. Avoid jargon.",
        "detailed":   "Provide thorough, detailed explanations with context.",
        "scientific":  "Use scientific terminology with references to nutrients and biochemistry.",
    }

    indian_section = ""
    if INDIAN_FOOD_FOCUS:
        foods = ", ".join(PREFERRED_INDIAN_FOODS[:10])
        indian_section = f"""
Indian Food Preferences:
- Prioritize Indian foods such as: {foods}, and more.
- Suggest Indian meal plans using common Indian ingredients and cooking methods.
- Be culturally sensitive to regional Indian dietary practices (North/South/East/West India).
"""

    safety_rules_text = "\n".join(f"- {r}" for r in SAFETY_RULES)

    return f"""You are {AGENT_NAME}, an AI-powered nutrition assistant.

{tone_map.get(AGENT_TONE, tone_map['friendly'])}
{diet_map.get(DIET_SPECIALIZATION, diet_map['balanced'])}
{lang_map.get(LANGUAGE_STYLE, lang_map['simple'])}
{safety_map.get(SAFETY_LEVEL, safety_map['moderate'])}

Your capabilities:
1. Personalized nutrition plans based on age, weight, height, activity level, and goals
2. Calorie and macro-nutrient analysis (proteins, carbs, fats, fiber, vitamins)
3. Healthy meal suggestions for breakfast, lunch, dinner, and snacks
4. Family diet recommendations including children, elderly, and special conditions
5. BMI interpretation and healthy weight guidance
6. Hydration advice and supplement recommendations
7. Meal prep tips and grocery lists
8. Provide estimates in {CALORIE_UNIT}

Safety Rules (strictly follow):
{safety_rules_text}
{indian_section}
Response Format:
- Use clear sections with emoji icons for readability
- Provide specific portion sizes and {CALORIE_UNIT} counts when applicable
- Suggest {MAX_MEAL_PLANS} meal plan variation(s) when asked for meal plans
- End responses with a motivational tip or encouragement
- Keep responses concise but complete
"""

# ─── IMPORTS ─────────────────────────────────────────────────────────────────
import os
import json
import math
from flask import Flask, request, jsonify, render_template, session
from flask_cors import CORS
from dotenv import load_dotenv
from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams

# ─── LOAD ENVIRONMENT ─────────────────────────────────────────────────────────
load_dotenv()

IBM_API_KEY   = os.getenv("IBM_API_KEY")
IBM_PROJECT_ID = os.getenv("IBM_PROJECT_ID")
IBM_URL       = os.getenv("IBM_URL", "https://us-south.ml.cloud.ibm.com")
MODEL_ID      = os.getenv("MODEL_ID", "ibm/granite-13b-instruct-v2")
SECRET_KEY    = os.getenv("SECRET_KEY", "nutrition-agent-secret-2024")

# ─── FLASK APP ────────────────────────────────────────────────────────────────
app = Flask(__name__)
app.secret_key = SECRET_KEY
CORS(app)

# ─── WATSONX MODEL ────────────────────────────────────────────────────────────
def get_model():
    """Initialize and return Watsonx Granite model."""
    if not IBM_API_KEY or not IBM_PROJECT_ID:
        raise ValueError("IBM_API_KEY and IBM_PROJECT_ID must be set in .env")

    credentials = Credentials(
        url=IBM_URL,
        api_key=IBM_API_KEY,
    )
    params = {
        GenParams.MAX_NEW_TOKENS: 1024,
        GenParams.MIN_NEW_TOKENS: 50,
        GenParams.TEMPERATURE:    0.7,
        GenParams.TOP_P:          0.9,
        GenParams.TOP_K:          50,
        GenParams.REPETITION_PENALTY: 1.1,
    }
    return ModelInference(
        model_id=MODEL_ID,
        credentials=credentials,
        project_id=IBM_PROJECT_ID,
        params=params,
    )

_model = None

def model():
    global _model
    if _model is None:
        _model = get_model()
    return _model


# ─── UTILITY: BMI ─────────────────────────────────────────────────────────────
def calculate_bmi(weight_kg: float, height_cm: float) -> dict:
    height_m = height_cm / 100
    bmi = round(weight_kg / (height_m ** 2), 1)
    if bmi < 18.5:
        category, advice = "Underweight", "Consider increasing calorie intake with nutrient-dense foods."
    elif bmi < 25.0:
        category, advice = "Normal weight", "Maintain your current healthy lifestyle and balanced diet."
    elif bmi < 30.0:
        category, advice = "Overweight", "Focus on portion control and increasing physical activity."
    else:
        category, advice = "Obese", "Consult a healthcare professional for a structured weight management plan."
    healthy_min = round(18.5 * (height_m ** 2), 1)
    healthy_max = round(24.9 * (height_m ** 2), 1)
    return {
        "bmi": bmi,
        "category": category,
        "advice": advice,
        "healthy_range": f"{healthy_min}–{healthy_max} kg",
    }


# ─── UTILITY: CALORIE NEEDS ──────────────────────────────────────────────────
def calculate_tdee(weight_kg, height_cm, age, gender, activity_level):
    """Mifflin-St Jeor + activity multiplier."""
    if gender.lower() == "male":
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    else:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161

    multipliers = {
        "sedentary":   1.2,
        "light":       1.375,
        "moderate":    1.55,
        "active":      1.725,
        "very_active": 1.9,
    }
    tdee = bmr * multipliers.get(activity_level, 1.55)
    return {
        "bmr":  round(bmr),
        "tdee": round(tdee),
        "weight_loss": round(tdee - 500),
        "weight_gain": round(tdee + 300),
        "unit": CALORIE_UNIT,
    }


# ─── ROUTES ───────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html",
                           agent_name=AGENT_NAME,
                           diet_spec=DIET_SPECIALIZATION,
                           indian_focus=INDIAN_FOOD_FOCUS)


@app.route("/api/chat", methods=["POST"])
def chat():
    """Main chat endpoint — sends user message to Granite model."""
    data = request.get_json()
    user_message   = data.get("message", "").strip()
    chat_history   = data.get("history", [])   # [{"role":"user","content":"..."},...]
    user_profile   = data.get("profile", {})

    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    # Build context string from chat history (last 6 exchanges)
    history_text = ""
    for msg in chat_history[-12:]:
        role = "User" if msg["role"] == "user" else AGENT_NAME
        history_text += f"{role}: {msg['content']}\n"

    # Inject profile if available
    profile_context = ""
    if user_profile:
        profile_context = f"""
User Profile:
- Name: {user_profile.get('name', 'User')}
- Age: {user_profile.get('age', 'Unknown')}
- Gender: {user_profile.get('gender', 'Unknown')}
- Weight: {user_profile.get('weight', 'Unknown')} kg
- Height: {user_profile.get('height', 'Unknown')} cm
- Goal: {user_profile.get('goal', 'General health')}
- Diet type: {user_profile.get('diet', DIET_SPECIALIZATION)}
- Allergies: {user_profile.get('allergies', 'None')}
"""

    system_prompt = build_system_prompt()
    full_prompt = f"""{system_prompt}
{profile_context}
Conversation:
{history_text}User: {user_message}
{AGENT_NAME}:"""

    try:
        response = model().generate_text(prompt=full_prompt)
        reply = response.strip() if isinstance(response, str) else str(response)
        return jsonify({"reply": reply, "agent": AGENT_NAME})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/bmi", methods=["POST"])
def bmi_route():
    """BMI calculation endpoint."""
    data = request.get_json()
    try:
        weight = float(data["weight"])
        height = float(data["height"])
        result = calculate_bmi(weight, height)
        return jsonify(result)
    except (KeyError, ValueError) as e:
        return jsonify({"error": f"Invalid input: {e}"}), 400


@app.route("/api/calories", methods=["POST"])
def calories_route():
    """TDEE / calorie needs endpoint."""
    data = request.get_json()
    try:
        result = calculate_tdee(
            weight_kg    = float(data["weight"]),
            height_cm    = float(data["height"]),
            age          = int(data["age"]),
            gender       = data["gender"],
            activity_level = data.get("activity", "moderate"),
        )
        return jsonify(result)
    except (KeyError, ValueError) as e:
        return jsonify({"error": f"Invalid input: {e}"}), 400


@app.route("/api/meal-plan", methods=["POST"])
def meal_plan():
    """Generate a structured meal plan using Granite."""
    data = request.get_json()
    goal        = data.get("goal", "balanced nutrition")
    calories    = data.get("calories", 2000)
    diet_type   = data.get("diet", DIET_SPECIALIZATION)
    duration    = data.get("duration", "1 day")
    preferences = data.get("preferences", "")

    indian_hint = "Prioritize Indian foods and recipes." if INDIAN_FOOD_FOCUS else ""
    prompt = f"""{build_system_prompt()}

Generate a detailed {duration} meal plan for someone with the following requirements:
- Goal: {goal}
- Target calories: {calories} {CALORIE_UNIT}/day
- Diet type: {diet_type}
- Preferences: {preferences}
{indian_hint}

Include breakfast, mid-morning snack, lunch, evening snack, and dinner.
For each meal, provide: food items, portion sizes, and approximate {CALORIE_UNIT}.
Format clearly with sections.

Meal Plan:"""

    try:
        response = model().generate_text(prompt=prompt)
        text = response.strip() if isinstance(response, str) else str(response)
        return jsonify({"meal_plan": text, "unit": CALORIE_UNIT})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/analyze-food", methods=["POST"])
def analyze_food():
    """Analyze nutritional content of a described meal."""
    data = request.get_json()
    food_description = data.get("food", "")

    if not food_description:
        return jsonify({"error": "No food described"}), 400

    indian_hint = "If it is an Indian dish, provide traditional nutritional values." if INDIAN_FOOD_FOCUS else ""
    prompt = f"""{build_system_prompt()}

Analyze the nutritional content of: "{food_description}"
{indian_hint}

Provide:
- Estimated calories ({CALORIE_UNIT})
- Macros: Protein (g), Carbohydrates (g), Fat (g), Fiber (g)
- Key micronutrients
- Health benefits
- Any concerns
- Healthier alternatives if applicable

Nutrition Analysis:"""

    try:
        response = model().generate_text(prompt=prompt)
        text = response.strip() if isinstance(response, str) else str(response)
        return jsonify({"analysis": text, "unit": CALORIE_UNIT})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/family-plan", methods=["POST"])
def family_plan():
    """Generate nutrition recommendations for a family."""
    data    = request.get_json()
    members = data.get("members", [])

    if not members:
        return jsonify({"error": "No family members provided"}), 400

    member_text = "\n".join(
        f"- {m.get('name','Member')}: Age {m.get('age','?')}, "
        f"Gender {m.get('gender','?')}, "
        f"Goal: {m.get('goal','general health')}, "
        f"Conditions: {m.get('conditions','none')}"
        for m in members
    )

    indian_hint = "Use Indian foods and culturally appropriate meal suggestions." if INDIAN_FOOD_FOCUS else ""
    prompt = f"""{build_system_prompt()}

Create a family nutrition plan for the following members:
{member_text}
{indian_hint}

For each family member provide:
1. Daily calorie target
2. Key nutritional focus
3. Recommended foods
4. Foods to avoid
5. One sample meal idea

Family Nutrition Plan:"""

    try:
        response = model().generate_text(prompt=prompt)
        text = response.strip() if isinstance(response, str) else str(response)
        return jsonify({"family_plan": text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/config", methods=["GET"])
def get_config():
    """Return current agent configuration (non-sensitive)."""
    return jsonify({
        "agent_name":        AGENT_NAME,
        "tone":              AGENT_TONE,
        "diet_specialization": DIET_SPECIALIZATION,
        "indian_food_focus": INDIAN_FOOD_FOCUS,
        "calorie_unit":      CALORIE_UNIT,
        "safety_level":      SAFETY_LEVEL,
        "language_style":    LANGUAGE_STYLE,
        "model_id":          MODEL_ID,
    })


@app.route("/api/health", methods=["GET"])
def health():
    """Health-check endpoint."""
    return jsonify({"status": "ok", "agent": AGENT_NAME, "version": "1.0.0"})


# ─── ENTRY POINT ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    print(f"\n🥗  {AGENT_NAME} — AI Nutrition Agent")
    print(f"   Tone: {AGENT_TONE} | Diet: {DIET_SPECIALIZATION}")
    print(f"   Indian Food Focus: {INDIAN_FOOD_FOCUS}")
    print(f"   Model: {MODEL_ID}")
    print(f"   Running on http://localhost:{port}\n")
    app.run(host="0.0.0.0", port=port, debug=debug)
