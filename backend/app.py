from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


FOOD_ITEMS = [
    {"name": "Idli Sambar", "cost": 35, "protein": 8, "calories": 230, "type": "veg", "quantity": "2 idli + 1 bowl"},
    {"name": "Poha with Peanuts", "cost": 30, "protein": 7, "calories": 250, "type": "veg", "quantity": "1 plate"},
    {"name": "Oats Bowl", "cost": 45, "protein": 10, "calories": 190, "type": "veg", "quantity": "50g oats"},
    {"name": "Milk", "cost": 28, "protein": 6, "calories": 150, "type": "veg", "quantity": "250ml"},
    {"name": "Curd", "cost": 25, "protein": 5, "calories": 95, "type": "veg", "quantity": "150g"},
    {"name": "Banana", "cost": 10, "protein": 1, "calories": 105, "type": "veg", "quantity": "1 medium"},
    {"name": "Apple", "cost": 32, "protein": 1, "calories": 95, "type": "veg", "quantity": "1 medium"},
    {"name": "Roti", "cost": 12, "protein": 3, "calories": 110, "type": "veg", "quantity": "1 roti"},
    {"name": "Rice", "cost": 30, "protein": 4, "calories": 260, "type": "veg", "quantity": "1 cup cooked"},
    {"name": "Dal", "cost": 35, "protein": 9, "calories": 180, "type": "veg", "quantity": "1 bowl"},
    {"name": "Rajma", "cost": 42, "protein": 12, "calories": 215, "type": "veg", "quantity": "1 bowl"},
    {"name": "Chickpeas", "cost": 38, "protein": 13, "calories": 220, "type": "veg", "quantity": "1 bowl"},
    {"name": "Soybean Curry", "cost": 40, "protein": 26, "calories": 210, "type": "veg", "quantity": "100g cooked"},
    {"name": "Paneer Bhurji", "cost": 75, "protein": 18, "calories": 265, "type": "veg", "quantity": "100g paneer"},
    {"name": "Tofu Stir Fry", "cost": 55, "protein": 14, "calories": 145, "type": "veg", "quantity": "100g tofu"},
    {"name": "Sprouts Salad", "cost": 32, "protein": 11, "calories": 120, "type": "veg", "quantity": "1 bowl"},
    {"name": "Green Peas", "cost": 30, "protein": 7, "calories": 100, "type": "veg", "quantity": "1 bowl"},
    {"name": "Besan Chilla", "cost": 36, "protein": 10, "calories": 190, "type": "veg", "quantity": "2 chilla"},
    {"name": "Mixed Vegetables", "cost": 28, "protein": 4, "calories": 90, "type": "veg", "quantity": "1 bowl"},
    {"name": "Peanut Butter Toast", "cost": 60, "protein": 12, "calories": 285, "type": "veg", "quantity": "2 slices"},
    {"name": "Almonds", "cost": 70, "protein": 8, "calories": 170, "type": "veg", "quantity": "25g"},
    {"name": "Cheese Sandwich", "cost": 55, "protein": 11, "calories": 260, "type": "veg", "quantity": "1 sandwich"},
    {"name": "Quinoa Bowl", "cost": 65, "protein": 9, "calories": 185, "type": "veg", "quantity": "1 bowl"},
    {"name": "Whey Protein Shake", "cost": 108, "protein": 50, "calories": 240, "type": "veg", "quantity": "1 scoop shake"},
    {"name": "Greek Yogurt", "cost": 58, "protein": 15, "calories": 130, "type": "veg", "quantity": "170g cup"},
    {"name": "Sattu Drink", "cost": 22, "protein": 9, "calories": 150, "type": "veg", "quantity": "1 glass"},
    {"name": "Eggs", "cost": 24, "protein": 12, "calories": 155, "type": "non-veg", "quantity": "2 eggs"},
    {"name": "Boiled Egg Whites", "cost": 30, "protein": 14, "calories": 80, "type": "non-veg", "quantity": "4 whites"},
    {"name": "Chicken Breast", "cost": 95, "protein": 31, "calories": 210, "type": "non-veg", "quantity": "120g grilled"},
    {"name": "Chicken Curry", "cost": 85, "protein": 27, "calories": 250, "type": "non-veg", "quantity": "1 bowl"},
    {"name": "Chicken Liver", "cost": 65, "protein": 21, "calories": 175, "type": "non-veg", "quantity": "100g"},
    {"name": "Chicken Sausage", "cost": 58, "protein": 13, "calories": 230, "type": "non-veg", "quantity": "2 pieces"},
    {"name": "Fish Curry", "cost": 85, "protein": 24, "calories": 240, "type": "non-veg", "quantity": "1 bowl"},
    {"name": "Grilled Fish", "cost": 100, "protein": 30, "calories": 220, "type": "non-veg", "quantity": "120g fillet"},
    {"name": "Tuna", "cost": 90, "protein": 28, "calories": 180, "type": "non-veg", "quantity": "100g"},
    {"name": "Sardines", "cost": 70, "protein": 22, "calories": 205, "type": "non-veg", "quantity": "100g"},
    {"name": "Prawns", "cost": 110, "protein": 25, "calories": 160, "type": "non-veg", "quantity": "120g"},
    {"name": "Turkey Slices", "cost": 105, "protein": 29, "calories": 195, "type": "non-veg", "quantity": "100g"},
    {"name": "Mutton Curry", "cost": 130, "protein": 24, "calories": 360, "type": "non-veg", "quantity": "1 bowl"},
    {"name": "Omelette", "cost": 34, "protein": 14, "calories": 190, "type": "non-veg", "quantity": "2 egg omelette"},
    {"name": "Egg Fried Rice", "cost": 62, "protein": 16, "calories": 360, "type": "non-veg", "quantity": "1 plate"},
    {"name": "Chicken Soup", "cost": 50, "protein": 16, "calories": 130, "type": "non-veg", "quantity": "1 bowl"},
]

MEAL_NAMES = ["Breakfast", "Lunch", "Dinner", "Snack 1", "Snack 2", "Snack 3"]


def filter_items(food_type):
    if food_type in {"veg", "non-veg"}:
        return [item for item in FOOD_ITEMS if item["type"] == food_type]
    return FOOD_ITEMS[:]


def summarize(items, meal_count):
    meals = distribute_into_meals(items, meal_count)
    return {
        "meals": meals,
        "items": items,
        "total_cost": sum(item["cost"] for item in items),
        "total_protein": sum(item["protein"] for item in items),
        "total_calories": sum(item["calories"] for item in items),
    }


def meal_totals(items):
    return {
        "total_cost": sum(item["cost"] for item in items),
        "total_protein": sum(item["protein"] for item in items),
        "total_calories": sum(item["calories"] for item in items),
    }


def distribute_into_meals(items, meal_count):
    """Put selected foods into meal buckets while keeping protein reasonably balanced."""
    meal_count = max(1, min(meal_count, len(MEAL_NAMES)))
    meals = [
        {"name": MEAL_NAMES[index], "items": []}
        for index in range(meal_count)
    ]

    for item in sorted(items, key=lambda food: food["protein"], reverse=True):
        lightest_meal = min(meals, key=lambda meal: meal_totals(meal["items"])["total_protein"])
        lightest_meal["items"].append(item)

    for meal in meals:
        meal.update(meal_totals(meal["items"]))

    return meals


def greedy_plan(items, budget, max_calories, meal_count):
    """Pick highest protein-per-rupee foods first while budget and calories remain."""
    selected = []
    remaining_budget = budget
    remaining_calories = max_calories

    sorted_items = sorted(
        items,
        key=lambda item: (item["protein"] / item["cost"], item["protein"] / item["calories"]),
        reverse=True,
    )

    for item in sorted_items:
        if item["cost"] <= remaining_budget and item["calories"] <= remaining_calories:
            selected.append(item)
            remaining_budget -= item["cost"]
            remaining_calories -= item["calories"]

    return summarize(selected, meal_count)


def dp_plan(items, budget, max_calories, meal_count):
    """
    0/1 knapsack using a 1D DP array over budget.
    dp[b] stores calorie states for budget b: calories -> (protein, selected indices).
    The budget loop runs in reverse so every food item can be selected at most once.
    """
    dp = [{0: (0, ())} for _ in range(budget + 1)]

    for index, item in enumerate(items):
        cost = item["cost"]
        calories = item["calories"]
        protein = item["protein"]

        for current_budget in range(budget, cost - 1, -1):
            previous_budget = current_budget - cost
            previous_states = list(dp[previous_budget].items())

            for used_calories, (current_protein, selected_indices) in previous_states:
                next_calories = used_calories + calories

                if next_calories > max_calories:
                    continue

                candidate = (current_protein + protein, selected_indices + (index,))
                existing = dp[current_budget].get(next_calories)

                if existing is None or candidate[0] > existing[0]:
                    dp[current_budget][next_calories] = candidate

    best_budget = 0
    best_calories = 0
    best_protein = 0
    best_indices = ()

    for used_budget, calorie_states in enumerate(dp):
        for used_calories, (protein, selected_indices) in calorie_states.items():
            if (protein, -used_budget, -used_calories) > (best_protein, -best_budget, -best_calories):
                best_budget = used_budget
                best_calories = used_calories
                best_protein = protein
                best_indices = selected_indices

    selected = [items[index] for index in best_indices]
    return summarize(selected, meal_count)


def parse_request(payload):
    budget = payload.get("budget")
    max_calories = payload.get("max_calories")
    meal_count = payload.get("meal_count", 3)
    food_type = payload.get("food_type", "all")

    if budget is None:
        raise ValueError("Budget is required.")

    if max_calories in ("", None):
        raise ValueError("Max calories is required for the daily plan.")

    try:
        budget = int(budget)
        max_calories = int(max_calories)
        meal_count = int(meal_count)
    except (TypeError, ValueError):
        raise ValueError("Budget, meals per day, and max calories must be numbers.")

    if budget <= 0:
        raise ValueError("Budget must be greater than zero.")

    if max_calories <= 0:
        raise ValueError("Max calories must be greater than zero.")

    if meal_count < 1 or meal_count > len(MEAL_NAMES):
        raise ValueError(f"Meals per day must be between 1 and {len(MEAL_NAMES)}.")

    if budget > 5000 or max_calories > 6000:
        raise ValueError("Use budget up to 5000 and calories up to 6000 for fast optimization.")

    if food_type not in {"veg", "non-veg", "all"}:
        raise ValueError("Food type must be veg, non-veg, or all.")

    return budget, max_calories, meal_count, food_type


@app.route("/optimize", methods=["POST"])
def optimize():
    try:
        budget, max_calories, meal_count, food_type = parse_request(request.get_json(force=True) or {})
    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    items = filter_items(food_type)

    return jsonify(
        {
            "constraints": {
                "budget": budget,
                "max_calories": max_calories,
                "meal_count": meal_count,
                "food_type": food_type,
            },
            "greedy": greedy_plan(items, budget, max_calories, meal_count),
            "dp": dp_plan(items, budget, max_calories, meal_count),
        }
    )


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "items": len(FOOD_ITEMS)})


if __name__ == "__main__":
    app.run(debug=True)
