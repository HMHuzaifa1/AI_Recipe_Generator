    # # import os
    # # from pathlib import Path
    # # from threading import Timer
    # # import time
    # # import webbrowser

    # # from dotenv import load_dotenv
    # # from flask import Flask, jsonify, request, send_file
    # # from google import genai
    # # from google.genai import types

    # # BASE_DIR = Path(__file__).resolve().parent
    # # load_dotenv(BASE_DIR / ".env", override=True)


    # # def load_api_keys() -> list[str]:
    # #     raw_multi = os.getenv("GEMINI_API_KEYS", "").strip()
    # #     raw_single = os.getenv("GEMINI_API_KEY", "").strip()

    # #     keys = []
    # #     for source in (raw_multi, raw_single):
    # #         if not source:
    # #             continue
    # #         for item in source.split(","):
    # #             cleaned = item.strip().strip('"').strip("'")
    # #             if cleaned and cleaned not in keys:
    # #                 keys.append(cleaned)
    # #     return keys


    # # API_KEYS = load_api_keys()
    # # ACTIVE_MODEL = "gemini-3.8-flash"

    # # app = Flask(__name__)

    # # DEFAULT_INGREDIENTS = {
    # #     "salt",
    # #     "black pepper",
    # #     "cooking oil",
    # #     "red chilli",
    # #     "coriander powder",
    # #     "onion",
    # #     "ginger",
    # #     "tomato",
    # #     "green chilli",
    # #     "garlic",
    # # }

    # # AVAILABLE_INGREDIENTS = {
    # #     "potato",
    # #     "carrot",
    # #     "capsicum",
    # #     "broccoli",
    # #     "spinach",
    # #     "peas",
    # #     "cauliflower",
    # #     "eggplant",
    # #     "cucumber",
    # #     "cabbage",
    # #     "okra",
    # #     "corn",
    # #     "mushroom",
    # #     "radish",
    # #     "pumpkin",
    # #     "bitter gourd",
    # #     "bottle gourd",
    # #     "ridge gourd",
    # #     "turnip",
    # #     "sweet potato",
    # #     "green beans",
    # #     "moong dal",
    # #     "masoor dal",
    # #     "chana dal",
    # #     "toor dal",
    # #     "urad dal",
    # # }


    # # def generate_recipe_with_gemini(selected_ingredients: list[str]) -> str:
    # #     if not API_KEYS:
    # #         raise RuntimeError(
    # #             "Your API key is not working. Please add a valid Gemini API key in the .env file as GEMINI_API_KEY or GEMINI_API_KEYS."
    # #         )

    # #     selected_str = ", ".join(selected_ingredients)
    # #     pantry_str = ", ".join(sorted(DEFAULT_INGREDIENTS))

    # #     prompt = f"""
    # # You are a friendly Pakistani home-cooking chef.
    # # The user selected these main vegetables/dals: {selected_str}.
    # # Assume basic Pakistani kitchen staples may also be available if helpful: {pantry_str}.

    # # Create ONE authentic, delicious Pakistani vegetarian recipe using primarily the selected ingredients ({selected_str}).
    # # Format the response cleanly with clear headings and bullet/numbered points, using this structure:

    # # 🍲 [Recipe Name in English/Roman Urdu as commonly known in Pakistan]
    # # ⏱ Cooking Time: [e.g., 30 minutes]

    # # 🥕 INGREDIENTS
    # # • [quantity] [ingredient]

    # # 👨‍🍳 COOKING INSTRUCTIONS
    # # 1. [Step 1]
    # # 2. [Step 2]

    # # 💡 Chef Tip: [1 short practical tip]

    # # Keep instructions clear, practical, and easy to follow. Do not include code blocks or markdown fences.
    # # """.strip()

    # #     last_error = None

    # #     for idx, key in enumerate(API_KEYS, start=1):
    # #         client = genai.Client(
    # #             api_key=key,
    # #             http_options=types.HttpOptions(timeout=20000),
    # #         )

    # #         for attempt in range(1, 3):
    # #             try:
    # #                 print(
    # #                     f"--> Trying Key #{idx}/{len(API_KEYS)} ({key[:4]}...{key[-4:]}) with {ACTIVE_MODEL}",
    # #                     flush=True,
    # #                 )
    # #                 response = client.models.generate_content(
    # #                     model=ACTIVE_MODEL,
    # #                     contents=prompt,
    # #                 )

    # #                 recipe_text = (response.text or "").strip()
    # #                 if not recipe_text:
    # #                     raise RuntimeError("Gemini se khali response aaya.")

    # #                 print(f"<-- Success with Key #{idx}", flush=True)
    # #                 return recipe_text

    # #             except Exception as error:
    # #                 last_error = error
    # #                 err_str = str(error)
    # #                 print(f"!! Key #{idx} failed: {repr(error)}", flush=True)

    # #                 is_quota = "429" in err_str or "RESOURCE_EXHAUSTED" in err_str
    # #                 is_invalid = "400" in err_str and "API_KEY_INVALID" in err_str
    # #                 is_busy = "503" in err_str or "UNAVAILABLE" in err_str

    # #                 if is_quota or is_invalid:
    # #                     break

    # #                 if is_busy and attempt < 2:
    # #                     time.sleep(2)
    # #                     continue

    # #                 if is_busy:
    # #                     break

    # #                 raise last_error

    # #     raise last_error or RuntimeError("Tamam API keys ka quota khatam ho gaya hai.")


    # # @app.route("/")
    # # def home():
    # #     return send_file(BASE_DIR / "index.html")


    # # @app.route("/api/recipe", methods=["POST"])
    # # def recipe_api():
    # #     try:
    # #         data = request.get_json(silent=True) or {}
    # #         ingredients = data.get("ingredients", [])

    # #         if not isinstance(ingredients, list):
    # #             return jsonify({
    # #                 "success": False,
    # #                 "error": "Ingredients ki list valid nahi hai."
    # #             }), 400

    # #         ingredients = [
    # #             str(item).strip().lower()
    # #             for item in ingredients
    # #             if isinstance(item, str) and item.strip()
    # #         ]
    # #         ingredients = list(dict.fromkeys(ingredients))

    # #         if not ingredients:
    # #             return jsonify({
    # #                 "success": False,
    # #                 "error": "Pehle kam az kam aik vegetable ya dal select karein."
    # #             }), 400

    # #         if len(ingredients) > 12:
    # #             return jsonify({
    # #                 "success": False,
    # #                 "error": "Maximum 12 ingredients select kar sakte hain."
    # #             }), 400

    # #         for ingredient in ingredients:
    # #             if ingredient not in AVAILABLE_INGREDIENTS:
    # #                 return jsonify({
    # #                     "success": False,
    # #                     "error": f"Invalid ingredient: {ingredient}"
    # #                 }), 400

    # #         final_recipe = generate_recipe_with_gemini(ingredients)

    # #         return jsonify({
    # #             "success": True,
    # #             "recipe": final_recipe
    # #         })

    # #     except Exception as error:
    # #         print("Gemini Recipe Error:", repr(error), flush=True)
    # #         err_str = str(error)

    # #         if "429" in err_str or "RESOURCE_EXHAUSTED" in err_str:
    # #             friendly_msg = (
    # #                 "Tamam API keys ka daily quota exceed ho gaya hai. "
    # #                 "Nayi key .env mein add kar ke server restart karein."
    # #             )
    # #         elif "503" in err_str or "UNAVAILABLE" in err_str:
    # #             friendly_msg = (
    # #                 "Gemini AI servers par temporary rush hai. "
    # #                 "2–3 second ruk kar dobara Generate button dabayein."
    # #             )
    # #         else:
    # #             friendly_msg = f"Gemini Error: {error}"

    # #         return jsonify({
    # #             "success": False,
    # #             "error": friendly_msg
    # #         }), 500


    # # def open_browser():
    # #     webbrowser.open("http://127.0.0.1:5000")


    # # if __name__ == "__main__":
    # #     print(f"Loaded {len(API_KEYS)} Gemini API key(s).", flush=True)
    # #     Timer(1, open_browser).start()
    # #     app.run(
    # #         host="127.0.0.1",
    # #         port=5000,
    # #         debug=True,
    # #         use_reloader=False
    # #     )









    # import os
    # from pathlib import Path
    # import random
    # from threading import Timer
    # import time
    # import webbrowser

    # from dotenv import load_dotenv
    # from flask import Flask, jsonify, request, send_file
    # from google import genai
    # from google.genai import types

    # BASE_DIR = Path(__file__).resolve().parent
    # load_dotenv(BASE_DIR / ".env", override=True)


    # def load_api_keys() -> list[str]:
    #     raw_multi = os.getenv("GEMINI_API_KEYS", "").strip()
    #     raw_single = os.getenv("GEMINI_API_KEY", "").strip()

    #     keys = []
    #     for source in (raw_multi, raw_single):
    #         if not source:
    #             continue
    #         for item in source.split(","):
    #             cleaned = item.strip().strip('"').strip("'")
    #             if cleaned and cleaned not in keys:
    #                 keys.append(cleaned)
    #     return keys


    # API_KEYS = load_api_keys()
    # ACTIVE_MODEL = "gemini-2.5-flash"  # Fixed valid model name

    # app = Flask(__name__)

    # DEFAULT_INGREDIENTS = {
    #     "salt",
    #     "black pepper",
    #     "cooking oil",
    #     "red chilli",
    #     "coriander powder",
    #     "onion",
    #     "ginger",
    #     "tomato",
    #     "green chilli",
    #     "garlic",
    # }

    # AVAILABLE_INGREDIENTS = {
    #     "potato",
    #     "carrot",
    #     "capsicum",
    #     "broccoli",
    #     "spinach",
    #     "peas",
    #     "cauliflower",
    #     "eggplant",
    #     "cucumber",
    #     "cabbage",
    #     "okra",
    #     "corn",
    #     "mushroom",
    #     "radish",
    #     "pumpkin",
    #     "bitter gourd",
    #     "bottle gourd",
    #     "ridge gourd",
    #     "turnip",
    #     "sweet potato",
    #     "green beans",
    #     "moong dal",
    #     "masoor dal",
    #     "chana dal",
    #     "toor dal",
    #     "urad dal",
    # }

    # # Roman Urdu / Pakistani names mapping for offline recipe builder
    # PAKISTANI_NAMES = {
    #     "potato": "Aloo",
    #     "carrot": "Gajar",
    #     "capsicum": "Shimla Mirch",
    #     "broccoli": "Broccoli",
    #     "spinach": "Palak",
    #     "peas": "Matar",
    #     "cauliflower": "Gobhi",
    #     "eggplant": "Baingan",
    #     "cucumber": "Kheera",
    #     "cabbage": "Band Gobhi",
    #     "okra": "Bhindi",
    #     "corn": "Makai",
    #     "mushroom": "Mushroom",
    #     "radish": "Mooli",
    #     "pumpkin": "Kaddu",
    #     "bitter gourd": "Karela",
    #     "bottle gourd": "Lauki",
    #     "ridge gourd": "Tori",
    #     "turnip": "Shaljam",
    #     "sweet potato": "Shakarkandi",
    #     "green beans": "Phaliyan",
    #     "moong dal": "Moong Dal",
    #     "masoor dal": "Masoor Dal",
    #     "chana dal": "Chana Dal",
    #     "toor dal": "Toor Dal",
    #     "urad dal": "Maash ki Dal",
    # }

    # # Famous Pakistani Combo Titles
    # SPECIAL_COMBOS = {
    #     frozenset({"potato", "peas"}): "Aloo Matar ka Salan",
    #     frozenset({"potato", "cauliflower"}): "Aloo Gobhi Masala",
    #     frozenset({"potato", "spinach"}): "Aloo Palak ki Sabzi",
    #     frozenset({"potato", "eggplant"}): "Aloo Baingan Masala",
    #     frozenset({"potato", "capsicum"}): "Aloo Shimla Mirch",
    #     frozenset({"potato", "carrot", "peas"}): "Mix Sabzi (Aloo Gajar Matar)",
    #     frozenset({"potato", "fenugreek"}): "Aloo Methi",
    #     frozenset({"bitter gourd", "onion"}): "Pyaaz Wale Karele",
    #     frozenset({"chana dal", "bottle gourd"}): "Lauki Chana Dal",
    #     frozenset({"moong dal", "masoor dal"}): "Tadka Moong Masoor Dal",
    # }


    # def generate_offline_pakistani_recipe(selected_ingredients: list[str]) -> str:
    #     """Bina API ke authentic Pakistani style recipe generate karta hai."""
    #     ing_set = frozenset(selected_ingredients)
    #     dals = [i for i in selected_ingredients if "dal" in i]
    #     veggies = [i for i in selected_ingredients if "dal" not in i]

    #     # 1. Decide Recipe Title
    #     if ing_set in SPECIAL_COMBOS:
    #         title = SPECIAL_COMBOS[ing_set]
    #     elif len(selected_ingredients) == 1:
    #         item = selected_ingredients[0]
    #         urdu_name = PAKISTANI_NAMES.get(item, item.title())
    #         if "dal" in item:
    #             title = f"Shahi Tadka {urdu_name}"
    #         elif item == "okra":
    #             title = "Chatpati Masala Bhindi"
    #         elif item == "eggplant":
    #             title = "Baingan ka Bharta / Masala"
    #         else:
    #             title = f"Dhaba Style {urdu_name} Masala"
    #     else:
    #         urdu_parts = [PAKISTANI_NAMES.get(i, i.title()) for i in selected_ingredients[:3]]
    #         joined_name = " ".join(urdu_parts)
    #         if len(selected_ingredients) > 3:
    #             title = f"Lahori Mix Sabzi ({joined_name} & More)"
    #         elif dals and veggies:
    #             title = f"Punjabi {joined_name} Tarkari"
    #         else:
    #             title = f"Desi {joined_name} Masala"

    #     # 2. Build Ingredients List
    #     ing_lines = []
    #     for item in selected_ingredients:
    #         urdu_name = PAKISTANI_NAMES.get(item, item.title())
    #         if "dal" in item:
    #             ing_lines.append(f"- 1 cup {urdu_name} ({item.title()}), washed & soaked for 20 mins")
    #         elif item in {"spinach", "cabbage"}:
    #             ing_lines.append(f"- 2 cups {urdu_name} ({item.title()}), finely chopped")
    #         elif item in {"peas", "corn"}:
    #             ing_lines.append(f"- 1 cup {urdu_name} ({item.title()})")
    #         else:
    #             ing_lines.append(f"- 250g {urdu_name} ({item.title()}), washed & cut into bite-sized pieces")

    #     pantry_lines = [
    #         "- 1/3 cup Cooking Oil",
    #         "- 2 medium Onions (Pyaaz), finely sliced",
    #         "- 2 medium Tomatoes (Tamatar), chopped",
    #         "- 1 tbsp Ginger-Garlic paste (Adrak Lehsan)",
    #         "- 2-3 Green Chillies (Hari Mirch), slit",
    #         "- 1 tsp Salt (Namak) or to taste",
    #         "- 1 tsp Red Chilli Powder (Lal Mirch)",
    #         "- 1 tsp Coriander Powder (Dhaniya Powder)",
    #         "- 1/2 tsp Black Pepper (Kali Mirch)",
    #         "- Fresh Coriander (Hara Dhaniya) for garnish",
    #     ]

    #     # 3. Build Cooking Steps based on Dal vs Sabzi
    #     if dals and not veggies:
    #         cook_time = "35 minutes"
    #         steps = [
    #             "Soaked dal ko 3 cup pani aur thode se namak ke saath 15–20 minute tak boil karein jab tak dal naram ho jaye.",
    #             "Ek alag pan mein cooking oil garam karein aur sliced onions ko golden brown hone tak fry karein.",
    #             "Ab adrak lehsan paste daal kar 1 minute bhunein, phir tamatar, lal mirch, dhaniya powder aur kali mirch shamil karein.",
    #             "Masale ko achi tarah bhunein jab tak oil alag na ho jaye.",
    #             "Boiled dal ko is tadka masale mein daalein, hari mirchein shamil karein aur halki aanch par 5–7 minute dum par pakayein.",
    #             "Hara dhaniya daal kar garma-garam roti ya chawal ke saath serve karein."
    #         ]
    #         tip = "Dal ko pakane se pehle 20 minute bhigo dene se dal jaldi galti hai aur zaiqa double ho jata hai."
    #     elif dals and veggies:
    #         cook_time = "40 minutes"
    #         steps = [
    #             "Dal ko 20 minute bhigo kar 2 cup pani mein 80% tak boil kar lein.",
    #             "Karahi mein oil garam kar ke pyaaz ko light golden fry karein, phir adrak lehsan paste daal kar 1 minute bhunein.",
    #             "Tamatar aur tamam masale (namak, lal mirch, dhaniya powder) daal kar masala achi tarah bhunein.",
    #             "Ab kati hui sabziyan daal kar 4–5 minute tez aanch par bhunein, phir boiled dal shamil karein.",
    #             "1/2 cup pani daal kar dhakkan dhaanp dein aur halki aanch par 10–12 minute pakayein jab tak dal aur sabzi yakjaan ho jayein.",
    #             "Aakhir mein kali mirch aur hari mirch chirak kar serve karein."
    #         ]
    #         tip = "Aakhir mein 1 chammach desi ghee ya makhan ka tadka lagane se bilkul dhaba jaisa zaiqa aata hai."
    #     else:
    #         cook_time = "25-30 minutes"
    #         steps = [
    #             "Karahi mein cooking oil garam karein aur pyaaz ko halka sunehri (golden) hone tak fry karein.",
    #             "Adrak lehsan paste daal kar 30 second bhunein taake kachapan khatam ho jaye.",
    #             "Tamatar, namak, lal mirch aur dhaniya powder shamil karein aur 3–4 minute bhunein jab tak masala oil chor de.",
    #             "Ab tamam kati hui sabziyan daal kar 3–4 minute achi tarah mix aur fry karein.",
    #             "Zaroorat ho to sirf 2–3 chammach pani chirak kar dhakkan dhaanp dein aur halki aanch par 12–15 minute dum par galne dein.",
    #             "Sabzi gal jaye to tez aanch par 2 minute bhunein, kali mirch aur hari mirch daal kar serve karein."
    #         ]
    #         tip = "Sabziyon ko hamesha halki aanch (dum) par apne hi pani mein pakayein; zyada pani dalne se sabzi ka asal zaiqa kam ho jata hai."

    #     all_ingredients_str = "\n".join(ing_lines + pantry_lines)
    #     steps_str = "\n".join(f"{idx}. {step}" for idx, step in enumerate(steps, start=1))

    #     return f"""🍲 {title}
    # ⏱ Cooking Time: {cook_time}

    # 🥕 INGREDIENTS
    # {all_ingredients_str}

    # 👨‍🍳 COOKING INSTRUCTIONS
    # {steps_str}

    # 💡 Chef Tip: {tip}"""


    # def generate_recipe_with_gemini(selected_ingredients: list[str]) -> str:
    #     # Agar API keys mojood nahi hain to direct offline generator chalayein
    #     if not API_KEYS:
    #         print("--> No API keys found. Using built-in Pakistani Recipe Engine.", flush=True)
    #         return generate_offline_pakistani_recipe(selected_ingredients)

    #     selected_str = ", ".join(selected_ingredients)
    #     pantry_str = ", ".join(sorted(DEFAULT_INGREDIENTS))

    #     prompt = f"""
    # You are a friendly Pakistani home-cooking chef.
    # The user selected these main vegetables/dals: {selected_str}.
    # Assume basic Pakistani kitchen staples may also be available if helpful: {pantry_str}.

    # Create ONE authentic, delicious Pakistani vegetarian recipe using primarily the selected ingredients ({selected_str}).
    # Format the response cleanly with clear headings and bullet/numbered points, using this structure:

    # 🍲 [Recipe Name in English/Roman Urdu as commonly known in Pakistan]
    # ⏱ Cooking Time: [e.g., 30 minutes]

    # 🥕 INGREDIENTS
    # - [quantity] [ingredient]

    # 👨‍🍳 COOKING INSTRUCTIONS
    # 1. [Step 1]
    # 2. [Step 2]

    # 💡 Chef Tip: [1 short practical tip]

    # Keep instructions clear, practical, and easy to follow. Do not include code blocks or markdown fences.
    # """.strip()

    #     for idx, key in enumerate(API_KEYS, start=1):
    #         client = genai.Client(
    #             api_key=key,
    #             http_options=types.HttpOptions(timeout=15000),
    #         )

    #         for attempt in range(1, 3):
    #             try:
    #                 print(
    #                     f"--> Trying Key #{idx}/{len(API_KEYS)} ({key[:4]}...{key[-4:]}) with {ACTIVE_MODEL}",
    #                     flush=True,
    #                 )
    #                 response = client.models.generate_content(
    #                     model=ACTIVE_MODEL,
    #                     contents=prompt,
    #                 )

    #                 recipe_text = (response.text or "").strip()
    #                 if not recipe_text:
    #                     raise RuntimeError("Gemini se khali response aaya.")

    #                 print(f"<-- Success with Key #{idx}", flush=True)
    #                 return recipe_text

    #             except Exception as error:
    #                 print(f"!! Key #{idx} failed: {repr(error)}", flush=True)
    #                 err_str = str(error)
    #                 if "503" in err_str or "UNAVAILABLE" in err_str:
    #                     if attempt < 2:
    #                         time.sleep(1)
    #                         continue
    #                 break

    #     # Agar tamam API keys fail ho jayein (quota/invalid/network), to fallback recipe dein
    #     print("--> All API keys failed/exhausted. Switching to Offline Pakistani Recipe Engine.", flush=True)
    #     return generate_offline_pakistani_recipe(selected_ingredients)


    # @app.route("/")
    # def home():
    #     return send_file(BASE_DIR / "index.html")


    # @app.route("/api/recipe", methods=["POST"])
    # def recipe_api():
    #     try:
    #         data = request.get_json(silent=True) or {}
    #         ingredients = data.get("ingredients", [])

    #         if not isinstance(ingredients, list):
    #             return jsonify({
    #                 "success": False,
    #                 "error": "Ingredients ki list valid nahi hai."
    #             }), 400

    #         ingredients = [
    #             str(item).strip().lower()
    #             for item in ingredients
    #             if isinstance(item, str) and item.strip()
    #         ]
    #         ingredients = list(dict.fromkeys(ingredients))

    #         if not ingredients:
    #             return jsonify({
    #                 "success": False,
    #                 "error": "Pehle kam az kam aik vegetable ya dal select karein."
    #             }), 400

    #         if len(ingredients) > 12:
    #             return jsonify({
    #                 "success": False,
    #                 "error": "Maximum 12 ingredients select kar sakte hain."
    #             }), 400

    #         for ingredient in ingredients:
    #             if ingredient not in AVAILABLE_INGREDIENTS:
    #                 return jsonify({
    #                     "success": False,
    #                     "error": f"Invalid ingredient: {ingredient}"
    #                 }), 400

    #         final_recipe = generate_recipe_with_gemini(ingredients)

    #         return jsonify({
    #             "success": True,
    #             "recipe": final_recipe
    #         })

    #     except Exception as error:
    #         print("Server Error:", repr(error), flush=True)
    #         return jsonify({
    #             "success": False,
    #             "error": f"Server Error: {error}"
    #         }), 500


    # def open_browser():
    #     webbrowser.open("http://127.0.0.1:5000")


    # if __name__ == "__main__":
    #     print(f"Loaded {len(API_KEYS)} Gemini API key(s).", flush=True)
    #     Timer(1, open_browser).start()
    #     app.run(
    #         host="127.0.0.1",
    #         port=5000,
    #         debug=True,
    #         use_reloader=False
    #     )










import os
import json
import urllib.error
import urllib.request
import webbrowser
from pathlib import Path
from threading import Timer

from dotenv import load_dotenv
from flask import Flask, jsonify, request, send_file

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)


# ============================================================
# API KEYS
# ============================================================
def load_api_keys() -> list[str]:
    raw_multi = os.getenv("GEMINI_API_KEYS", "").strip()
    raw_single = os.getenv("GEMINI_API_KEY", "").strip()

    keys = []
    for source in (raw_multi, raw_single):
        if not source:
            continue
        for item in source.split(","):
            cleaned = item.strip().strip('"').strip("'")
            if cleaned and cleaned not in keys:
                keys.append(cleaned)
    return keys


API_KEYS = load_api_keys()

# Models are tried in this order. If one fails, the next one is tried.
MODELS = ["gemini-3.8-flash", "gemini-3.5-flash-lite"]

app = Flask(__name__)


# ============================================================
# INGREDIENT DATA
# ============================================================
DEFAULT_INGREDIENTS = {
    "salt", "black pepper", "cooking oil", "red chilli", "coriander powder",
    "onion", "ginger", "tomato", "green chilli", "garlic",
}

AVAILABLE_INGREDIENTS = {
    "potato", "carrot", "capsicum", "broccoli", "spinach", "peas",
    "cauliflower", "eggplant", "cucumber", "cabbage", "okra", "corn",
    "mushroom", "radish", "pumpkin", "bitter gourd", "bottle gourd",
    "ridge gourd", "turnip", "sweet potato", "green beans",
    "moong dal", "masoor dal", "chana dal", "toor dal", "urad dal",
}

PAKISTANI_NAMES = {
    "potato": "Aloo",
    "carrot": "Gajar",
    "capsicum": "Shimla Mirch",
    "broccoli": "Broccoli",
    "spinach": "Palak",
    "peas": "Matar",
    "cauliflower": "Gobhi",
    "eggplant": "Baingan",
    "cucumber": "Kheera",
    "cabbage": "Band Gobhi",
    "okra": "Bhindi",
    "corn": "Makai",
    "mushroom": "Mushroom",
    "radish": "Mooli",
    "pumpkin": "Kaddu",
    "bitter gourd": "Karela",
    "bottle gourd": "Lauki",
    "ridge gourd": "Tori",
    "turnip": "Shaljam",
    "sweet potato": "Shakarkandi",
    "green beans": "Phaliyan",
    "moong dal": "Moong Dal",
    "masoor dal": "Masoor Dal",
    "chana dal": "Chana Dal",
    "toor dal": "Toor Dal",
    "urad dal": "Maash ki Dal",
}

SPECIAL_COMBOS = {
    frozenset({"potato", "peas"}): "Aloo Matar ka Salan",
    frozenset({"potato", "cauliflower"}): "Aloo Gobhi Masala",
    frozenset({"potato", "spinach"}): "Aloo Palak ki Sabzi",
    frozenset({"potato", "eggplant"}): "Aloo Baingan Masala",
    frozenset({"potato", "capsicum"}): "Aloo Shimla Mirch",
    frozenset({"potato", "carrot", "peas"}): "Mix Sabzi (Aloo Gajar Matar)",
    frozenset({"bitter gourd"}): "Pyaaz Wale Karele",
    frozenset({"chana dal", "bottle gourd"}): "Lauki Chana Dal",
    frozenset({"moong dal", "masoor dal"}): "Tadka Moong Masoor Dal",
}


# ============================================================
# OFFLINE RECIPE ENGINE (used only if Gemini fails)
# ============================================================
def generate_offline_pakistani_recipe(selected_ingredients: list[str]) -> str:
    ing_set = frozenset(selected_ingredients)
    dals = [i for i in selected_ingredients if "dal" in i]
    veggies = [i for i in selected_ingredients if "dal" not in i]

    # Recipe title
    if ing_set in SPECIAL_COMBOS:
        title = SPECIAL_COMBOS[ing_set]
    elif len(selected_ingredients) == 1:
        item = selected_ingredients[0]
        urdu_name = PAKISTANI_NAMES.get(item, item.title())
        if "dal" in item:
            title = f"Shahi Tadka {urdu_name}"
        elif item == "okra":
            title = "Chatpati Masala Bhindi"
        elif item == "eggplant":
            title = "Baingan ka Bharta / Masala"
        else:
            title = f"Dhaba Style {urdu_name} Masala"
    else:
        urdu_parts = [PAKISTANI_NAMES.get(i, i.title()) for i in selected_ingredients[:3]]
        joined_name = " ".join(urdu_parts)
        if len(selected_ingredients) > 3:
            title = f"Lahori Mix Sabzi ({joined_name} & More)"
        elif dals and veggies:
            title = f"Punjabi {joined_name} Tarkari"
        else:
            title = f"Desi {joined_name} Masala"

    # Ingredient list
    ing_lines = []
    for item in selected_ingredients:
        urdu_name = PAKISTANI_NAMES.get(item, item.title())
        if "dal" in item:
            ing_lines.append(f"- 1 cup {urdu_name} ({item.title()}), washed & soaked for 20 mins")
        elif item in {"spinach", "cabbage"}:
            ing_lines.append(f"- 2 cups {urdu_name} ({item.title()}), finely chopped")
        elif item in {"peas", "corn"}:
            ing_lines.append(f"- 1 cup {urdu_name} ({item.title()})")
        else:
            ing_lines.append(f"- 250g {urdu_name} ({item.title()}), washed & cut into bite-sized pieces")

    pantry_lines = [
        "- 1/3 cup Cooking Oil",
        "- 2 medium Onions (Pyaaz), finely sliced",
        "- 2 medium Tomatoes (Tamatar), chopped",
        "- 1 tbsp Ginger-Garlic paste (Adrak Lehsan)",
        "- 2-3 Green Chillies (Hari Mirch), slit",
        "- 1 tsp Salt (Namak) or to taste",
        "- 1 tsp Red Chilli Powder (Lal Mirch)",
        "- 1 tsp Coriander Powder (Dhaniya Powder)",
        "- 1/2 tsp Black Pepper (Kali Mirch)",
        "- Fresh Coriander (Hara Dhaniya) for garnish",
    ]

    # Steps
    if dals and not veggies:
        cook_time = "35 minutes"
        steps = [
            "Soaked dal ko 3 cup pani aur thode se namak ke saath 15-20 minute tak boil karein jab tak dal naram ho jaye.",
            "Ek alag pan mein cooking oil garam karein aur sliced onions ko golden brown hone tak fry karein.",
            "Ab adrak lehsan paste daal kar 1 minute bhunein, phir tamatar, lal mirch, dhaniya powder aur kali mirch shamil karein.",
            "Masale ko achi tarah bhunein jab tak oil alag na ho jaye.",
            "Boiled dal ko is tadka masale mein daalein, hari mirchein shamil karein aur halki aanch par 5-7 minute dum par pakayein.",
            "Hara dhaniya daal kar garma-garam roti ya chawal ke saath serve karein.",
        ]
        tip = "Dal ko pakane se pehle 20 minute bhigo dene se dal jaldi galti hai aur zaiqa double ho jata hai."
    elif dals and veggies:
        cook_time = "40 minutes"
        steps = [
            "Dal ko 20 minute bhigo kar 2 cup pani mein 80% tak boil kar lein.",
            "Karahi mein oil garam kar ke pyaaz ko light golden fry karein, phir adrak lehsan paste daal kar 1 minute bhunein.",
            "Tamatar aur tamam masale (namak, lal mirch, dhaniya powder) daal kar masala achi tarah bhunein.",
            "Ab kati hui sabziyan daal kar 4-5 minute tez aanch par bhunein, phir boiled dal shamil karein.",
            "1/2 cup pani daal kar dhakkan dhaanp dein aur halki aanch par 10-12 minute pakayein jab tak dal aur sabzi yakjaan ho jayein.",
            "Aakhir mein kali mirch aur hari mirch chirak kar serve karein.",
        ]
        tip = "Aakhir mein 1 chammach desi ghee ya makhan ka tadka lagane se bilkul dhaba jaisa zaiqa aata hai."
    else:
        cook_time = "25-30 minutes"
        steps = [
            "Karahi mein cooking oil garam karein aur pyaaz ko halka sunehri (golden) hone tak fry karein.",
            "Adrak lehsan paste daal kar 30 second bhunein taake kachapan khatam ho jaye.",
            "Tamatar, namak, lal mirch aur dhaniya powder shamil karein aur 3-4 minute bhunein jab tak masala oil chor de.",
            "Ab tamam kati hui sabziyan daal kar 3-4 minute achi tarah mix aur fry karein.",
            "Zaroorat ho to sirf 2-3 chammach pani chirak kar dhakkan dhaanp dein aur halki aanch par 12-15 minute dum par galne dein.",
            "Sabzi gal jaye to tez aanch par 2 minute bhunein, kali mirch aur hari mirch daal kar serve karein.",
        ]
        tip = "Sabziyon ko hamesha halki aanch (dum) par apne hi pani mein pakayein; zyada pani dalne se sabzi ka asal zaiqa kam ho jata hai."

    all_ingredients_str = "\n".join(ing_lines + pantry_lines)
    steps_str = "\n".join(f"{idx}. {step}" for idx, step in enumerate(steps, start=1))

    return f"""🍲 {title}
⏱ Cooking Time: {cook_time}

🥕 INGREDIENTS
{all_ingredients_str}

👨‍🍳 COOKING INSTRUCTIONS
{steps_str}

💡 Chef Tip: {tip}"""


# ============================================================
# GEMINI RECIPE GENERATOR
# Returns: (recipe_text, error_message_or_None)
# ============================================================
def generate_recipe_with_gemini(selected_ingredients: list[str]):
    if not API_KEYS:
        msg = "No API key found. Check that your .env file is in the same folder as this file and has GEMINI_API_KEY=your_key"
        print(f"--> {msg}", flush=True)
        return None, msg

    selected_str = ", ".join(selected_ingredients)
    pantry_str = ", ".join(sorted(DEFAULT_INGREDIENTS))

    prompt = f"""
You are a friendly Pakistani home-cooking chef.
The user selected these main vegetables/dals: {selected_str}.
Assume basic Pakistani kitchen staples may also be available if helpful: {pantry_str}.

Create ONE authentic, delicious Pakistani vegetarian recipe using primarily the selected ingredients ({selected_str}).
Format the response cleanly with clear headings and bullet/numbered points, using this structure:

🍲 [Recipe Name in English/Roman Urdu as commonly known in Pakistan]
⏱ Cooking Time: [e.g., 30 minutes]

🥕 INGREDIENTS
- [quantity] [ingredient]

👨‍🍳 COOKING INSTRUCTIONS
1. [Step 1]
2. [Step 2]

💡 Chef Tip: [1 short practical tip]

Keep instructions clear, practical, and easy to follow. Do not include code blocks or markdown fences.
""".strip()

    last_error = "Unknown error"

    service_unavailable = False

    for key_idx, key in enumerate(API_KEYS, start=1):
        key_is_bad = False

        for model in MODELS:
            if key_is_bad:
                break

            try:
                print(
                    f"--> Key #{key_idx}/{len(API_KEYS)} | {model}",
                    flush=True,
                )
                payload = json.dumps({
                    "model": model,
                    "input": prompt,
                    "store": False,
                }).encode("utf-8")
                req = urllib.request.Request(
                    "https://generativelanguage.googleapis.com/v1beta/interactions",
                    data=payload,
                    headers={
                        "Content-Type": "application/json",
                        "x-goog-api-key": key,
                    },
                    method="POST",
                )
                with urllib.request.urlopen(req, timeout=5) as response:
                    interaction = json.loads(response.read().decode("utf-8"))

                text_parts = []
                for step in interaction.get("steps", []):
                    if not isinstance(step, dict) or step.get("type") != "model_output":
                        continue
                    for part in step.get("content", []):
                        if isinstance(part, dict) and part.get("type") == "text":
                            text_parts.append(part.get("text", ""))
                text = "".join(text_parts).strip()
                if not text:
                    raise RuntimeError("Empty response from Gemini")

                print(f"<-- SUCCESS: Key #{key_idx}, {model}", flush=True)
                return text, None

            except urllib.error.HTTPError as error:
                body = error.read().decode("utf-8", errors="replace")
                err = f"HTTP {error.code}: {body}"
                last_error = f"{model}: {err[:250]}"
                print(f"!! FAILED Key #{key_idx} {model}: {err}", flush=True)

                if "API_KEY_INVALID" in err or "API key not valid" in err:
                    key_is_bad = True
                    break
                if error.code == 503:
                    service_unavailable = True

            except Exception as error:
                err = str(error)
                last_error = f"{model}: {err[:250]}"
                print(f"!! FAILED Key #{key_idx} {model}: {err}", flush=True)

                if "API_KEY_INVALID" in err or "API key not valid" in err:
                    key_is_bad = True
                    break
                if "503" in err or "UNAVAILABLE" in err or "service_unavailable" in err:
                    service_unavailable = True

        if service_unavailable:
            break

    print("--> All Gemini attempts failed. Using offline recipe.", flush=True)
    return None, last_error


# ============================================================
# ROUTES
# ============================================================
@app.route("/")
def home():
    return send_file(BASE_DIR / "index.html")


@app.route("/api/recipe", methods=["POST"])
def recipe_api():
    try:
        data = request.get_json(silent=True) or {}
        ingredients = data.get("ingredients", [])

        if not isinstance(ingredients, list):
            return jsonify({"success": False, "error": "Ingredients ki list valid nahi hai."}), 400

        ingredients = [
            str(item).strip().lower()
            for item in ingredients
            if isinstance(item, str) and item.strip()
        ]
        ingredients = list(dict.fromkeys(ingredients))

        if not ingredients:
            return jsonify({
                "success": False,
                "error": "Pehle kam az kam aik vegetable ya dal select karein.",
            }), 400

        if len(ingredients) > 12:
            return jsonify({
                "success": False,
                "error": "Maximum 12 ingredients select kar sakte hain.",
            }), 400

        for ingredient in ingredients:
            if ingredient not in AVAILABLE_INGREDIENTS:
                return jsonify({"success": False, "error": f"Invalid ingredient: {ingredient}"}), 400

        recipe, gemini_error = generate_recipe_with_gemini(ingredients)

        if recipe is None:
            # Gemini failed: show the offline recipe AND the real reason on screen
            offline = generate_offline_pakistani_recipe(ingredients)
            recipe = (
                "⚠️ GEMINI FAILED - showing offline recipe instead.\n"
                f"Reason: {gemini_error}\n"
                "------------------------------------------------\n\n"
                + offline
            )

        return jsonify({"success": True, "recipe": recipe})

    except Exception as error:
        print("Server Error:", repr(error), flush=True)
        return jsonify({"success": False, "error": f"Server Error: {error}"}), 500


# ============================================================
# START SERVER
# ============================================================
def open_browser():
    webbrowser.open("http://127.0.0.1:5000")


if __name__ == "__main__":
    print(f"Loaded {len(API_KEYS)} Gemini API key(s).", flush=True)
    Timer(1, open_browser).start()
    app.run(host="127.0.0.1", port=5000, debug=True, use_reloader=False)