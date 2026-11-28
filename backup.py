
# import os
# import webbrowser
# from pathlib import Path
# from threading import Timer

# from flask import Flask, jsonify, request, send_file
# from dotenv import load_dotenv
# from google import genai


# # ----------------------------------
# # PROJECT CONFIGURATION
# # ----------------------------------

# BASE_DIR = Path(__file__).resolve().parent

# load_dotenv(BASE_DIR / ".env")

# app = Flask(
#     __name__,
#     static_folder="static",
#     static_url_path="/static"
# )

# API_KEY = os.getenv("GEMINI_API_KEY")

# client = genai.Client(api_key=API_KEY) if API_KEY else None


# # ----------------------------------
# # ALLOWED VEGETABLES
# # ----------------------------------

# ALLOWED_INGREDIENTS = {
#     "potato", "tomato", "onion", "carrot",
#     "capsicum", "broccoli", "spinach", "peas",
#     "cauliflower", "eggplant", "cucumber",
#     "garlic", "ginger", "cabbage", "okra",
#     "green chili", "corn", "mushroom",
#     "radish", "pumpkin"
# }


# # ----------------------------------
# # HOME PAGE
# # ----------------------------------

# @app.route("/")
# def home():
#     return send_file(BASE_DIR / "index.html")


# # ----------------------------------
# # AI RECIPE GENERATOR
# # ----------------------------------

# @app.route("/api/recipe", methods=["POST"])
# def generate_recipe():

#     try:

#         if not client:
#             return jsonify({
#                 "success": False,
#                 "error": "Gemini API key is missing. Please check your .env file."
#             }), 500

#         data = request.get_json(silent=True) or {}

#         ingredients = data.get("ingredients", [])

#         if not isinstance(ingredients, list):
#             return jsonify({
#                 "success": False,
#                 "error": "Invalid ingredients format."
#             }), 400

#         ingredients = [
#             item.strip().lower()
#             for item in ingredients
#             if isinstance(item, str) and item.strip()
#         ]

#         ingredients = list(dict.fromkeys(ingredients))

#         if not ingredients:
#             return jsonify({
#                 "success": False,
#                 "error": "Please select at least one vegetable."
#             }), 400

#         if len(ingredients) > 12:
#             return jsonify({
#                 "success": False,
#                 "error": "Please select a maximum of 12 vegetables."
#             }), 400

#         invalid = [
#             item for item in ingredients
#             if item not in ALLOWED_INGREDIENTS
#         ]

#         if invalid:
#             return jsonify({
#                 "success": False,
#                 "error": "Some selected ingredients are not supported."
#             }), 400

#         selected = ", ".join(ingredients)

#         prompt = f"""
# You are an expert Pakistani home chef and recipe specialist.

# Your task is to generate ONE authentic Pakistani vegetable
# recipe using the user's selected vegetables.

# USER SELECTED VEGETABLES:
# {selected}

# STRICT RULES:

# 1. Generate ONLY Pakistani cuisine recipes.
# 2. Do not generate Indian, Chinese, Italian, Thai or
#    any other international cuisine.
# 3. The recipe must be suitable for Pakistani households.
# 4. Prefer traditional Pakistani cooking methods.
# 5. Use Pakistani spices such as:
#    - Haldi
#    - Red chili powder
#    - Dhania powder
#    - Zeera
#    - Garam masala
#    - Salt
# 6. Use the selected vegetables as the main ingredients.
# 7. You may include common kitchen essentials such as
#    oil, salt and spices.
# 8. Clearly mention all additional ingredients.
# 9. Give practical quantities and easy cooking instructions.
# 10. Do not claim that the recipe is Pakistani if it is not.

# RETURN THE RECIPE IN THIS FORMAT:

# 🍲 RECIPE NAME

# Short Description:

# Preparation Time:
# Cooking Time:
# Total Time:
# Servings:

# 🥬 MAIN INGREDIENTS:
# List each ingredient with its quantity.

# 🧂 ADDITIONAL SPICES:
# List spices and their quantities.

# 👨‍🍳 COOKING METHOD:
# Give numbered, detailed cooking steps.

# 💡 CHEF'S TIPS:
# Give useful Pakistani cooking tips.

# 🍽️ SERVING SUGGESTION:
# Explain how to serve the dish, for example with
# roti, chapati, paratha or rice where appropriate.

# Write in simple, friendly English.
# The recipe must be practical for a Pakistani kitchen.
# """

#         response = client.models.generate_content(
#             model="gemini-3.8-flash",
#             contents=prompt
#         )

#         recipe = response.text

#         if not recipe:
#             raise ValueError("AI returned an empty recipe.")

#         return jsonify({
#             "success": True,
#             "recipe": recipe
#         })

#     except Exception:
#         app.logger.exception("Recipe generation error")

#         return jsonify({
#             "success": False,
#             "error": "Unable to generate recipe. Please try again."
#         }), 500


# # ----------------------------------
# # RUN APPLICATION
# # ----------------------------------

# if __name__ == "__main__":

#     Timer(
#         1.5,
#         lambda: webbrowser.open("http://127.0.0.1:5000")
#     ).start()

#     app.run(
#         debug=True,
#         port=5000,
#         use_reloader=False
#     )











# import os
# import json
# import webbrowser
# from pathlib import Path
# from threading import Timer

# from flask import Flask, jsonify, request, send_file
# from dotenv import load_dotenv
# from google import genai


# # --------------------------------
# # 1. Basic setup
# # --------------------------------

# BASE_DIR = Path(__file__).resolve().parent

# load_dotenv(BASE_DIR / ".env")

# app = Flask(__name__)

# API_KEY = os.getenv("GEMINI_API_KEY")

# if not API_KEY:
#     raise ValueError(
#         "GEMINI_API_KEY .env file mein nahi mili."
#     )

# client = genai.Client(api_key=API_KEY)

# MODEL_NAME = "gemini-3.8-flash"


# # --------------------------------
# # 2. Default ingredients
# # --------------------------------

# DEFAULT_INGREDIENTS = {
#     "salt",
#     "black pepper",
#     "cooking oil",
#     "red chilli",
#     "coriander powder",
#     "onion",
#     "ginger",
#     "garlic"
# }


# # --------------------------------
# # 3. Available vegetables
# # --------------------------------

# AVAILABLE_INGREDIENTS = {
#     "potato",
#     "tomato",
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
#     "green chili",
#     "corn",
#     "mushroom",
#     "radish",
#     "pumpkin"
# }


# # --------------------------------
# # 4. Validate AI recipe
# # --------------------------------

# def validate_recipe(recipe_data, allowed_for_request):

#     if not isinstance(recipe_data, dict):
#         raise ValueError("AI ne valid recipe return nahi ki.")

#     if recipe_data.get("possible") is False:
#         reason = recipe_data.get(
#             "reason",
#             "In ingredients se recipe banana possible nahi."
#         )
#         return {
#             "possible": False,
#             "reason": str(reason)
#         }

#     required_fields = [
#         "name",
#         "ingredients",
#         "instructions",
#         "cooking_time"
#     ]

#     for field in required_fields:
#         if field not in recipe_data:
#             raise ValueError(
#                 f"Recipe mein {field} missing hai."
#             )

#     recipe_ingredients = recipe_data["ingredients"]

#     if not isinstance(recipe_ingredients, list):
#         raise ValueError("Ingredients ki list valid nahi.")

#     if not isinstance(recipe_data["instructions"], list):
#         raise ValueError("Instructions ki list valid nahi.")

#     if not recipe_ingredients:
#         raise ValueError("Recipe ingredients empty hain.")

#     # Check every ingredient
#     for item in recipe_ingredients:

#         if not isinstance(item, dict):
#             raise ValueError("Ingredient format invalid hai.")

#         ingredient_name = str(
#             item.get("name", "")
#         ).strip().lower()

#         if ingredient_name not in allowed_for_request:
#             raise ValueError(
#                 f"AI ne extra ingredient add kiya: {ingredient_name}"
#             )

#     return {
#         "possible": True,
#         "name": recipe_data["name"],
#         "ingredients": recipe_ingredients,
#         "instructions": recipe_data["instructions"],
#         "cooking_time": recipe_data["cooking_time"]
#     }


# # --------------------------------
# # 5. Format recipe for frontend
# # --------------------------------

# def format_recipe(recipe):

#     if recipe["possible"] is False:
#         return (
#             "Recipe Possible Nahi!\n\n"
#             + recipe["reason"]
#         )

#     output = ""

#     output += "🍲 " + str(recipe["name"]) + "\n\n"

#     output += "⏱ Cooking Time: "
#     output += str(recipe["cooking_time"]) + "\n\n"

#     output += "🥕 INGREDIENTS\n"

#     for item in recipe["ingredients"]:

#         name = item["name"]
#         quantity = item.get("quantity", "")

#         output += f"• {quantity} {name}\n"

#     output += "\n👨‍🍳 COOKING INSTRUCTIONS\n"

#     for index, instruction in enumerate(
#         recipe["instructions"], start=1
#     ):

#         output += f"{index}. {instruction}\n\n"

#     return output


# # --------------------------------
# # 6. Home page
# # --------------------------------

# @app.route("/")
# def home():

#     return send_file(BASE_DIR / "index.html")


# # --------------------------------
# # 7. Generate recipe API
# # --------------------------------

# @app.route("/api/recipe", methods=["POST"])
# def generate_recipe():

#     try:

#         data = request.get_json(silent=True) or {}

#         ingredients = data.get("ingredients", [])

#         if not isinstance(ingredients, list):
#             return jsonify({
#                 "success": False,
#                 "error": "Ingredients ki list bhejein."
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
#                 "error": "Pehle ingredients select karein."
#             }), 400

#         if len(ingredients) > 12:
#             return jsonify({
#                 "success": False,
#                 "error": "Maximum 12 ingredients select kar sakte hain."
#             }), 400

#         # Only allow known selectable ingredients
#         for ingredient in ingredients:

#             if ingredient not in AVAILABLE_INGREDIENTS:
#                 return jsonify({
#                     "success": False,
#                     "error": f"Invalid ingredient: {ingredient}"
#                 }), 400

#         # Selected ingredients + default pantry ingredients
#         allowed_for_request = (
#             set(ingredients) | DEFAULT_INGREDIENTS
#         )

#         allowed_list = sorted(allowed_for_request)

#         prompt = f"""
# You are an expert Pakistani chef.

# Your job is to generate authentic Pakistani recipes.

# STRICT RULES:

# 1. Use ONLY the ingredients listed below.
# 2. Do not add any ingredient outside this list.
# 3. The listed default pantry ingredients are always available.
# 4. Do not add water, turmeric, cumin, garam masala,
#    lemon, coriander leaves or any other unlisted ingredient.
# 5. Do not assume any ingredient is available unless listed.
# 6. Only generate Pakistani cuisine recipes.
# 7. If no reasonable recipe is possible, return possible=false.
# 8. Never invent a recipe just to satisfy the request.
# 9. Every ingredient used in the recipe must appear in
#    the ingredients list.
# 10. Cooking instructions must not introduce additional
#     food ingredients.

# AVAILABLE INGREDIENTS:
# {json.dumps(allowed_list)}

# Return ONLY valid JSON in this exact structure:

# {{
#     "possible": true,
#     "name": "Recipe name",
#     "cooking_time": "30 minutes",
#     "ingredients": [
#         {{
#             "name": "potato",
#             "quantity": "2 medium"
#         }}
#     ],
#     "instructions": [
#         "First cooking step",
#         "Second cooking step"
#     ]
# }}

# If no recipe is possible, return:

# {{
#     "possible": false,
#     "reason": "Explanation why no recipe is possible"
# }}
# """

#         # Ask Gemini to generate recipe
#         response = client.models.generate_content(
#             model=MODEL_NAME,
#             contents=prompt
#         )

#         ai_text = response.text.strip()

#         # Remove possible Markdown JSON formatting
#         if ai_text.startswith("```"):

#             ai_text = ai_text.replace(
#                 "```json", ""
#             ).replace("```", "").strip()

#         # Convert AI response into Python dictionary
#         recipe_data = json.loads(ai_text)

#         # Validate recipe against THIS request's ingredients
#         validated_recipe = validate_recipe(
#             recipe_data,
#             allowed_for_request
#         )

#         # Convert recipe into readable text
#         final_recipe = format_recipe(validated_recipe)

#         return jsonify({
#             "success": True,
#             "recipe": final_recipe
#         })

#     except json.JSONDecodeError:

#         return jsonify({
#             "success": False,
#             "error": "AI ka response valid JSON nahi tha. Dobara try karein."
#         }), 500

#     except Exception as error:

#         print("Recipe Error:", error)

#         return jsonify({
#             "success": False,
#             "error": str(error)
#         }), 500


# # --------------------------------
# # 8. Start Flask server
# # --------------------------------

# def open_browser():

#     webbrowser.open("http://127.0.0.1:5000")


# if __name__ == "__main__":

#     Timer(1, open_browser).start()

#     app.run(
#         host="127.0.0.1",
#         port=5000,
#         debug=True,
#         use_reloader=False
#     )
