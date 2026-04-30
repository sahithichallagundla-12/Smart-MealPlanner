# Smart Meal Planner

Smart Meal Planner is a small full-stack web app that creates a daily meal plan based on budget, calorie limit, meal count, and food preference. It compares a quick greedy selection against a dynamic programming optimization so users can see which plan gives the most protein while staying within their constraints.

## Features

- Generate meal plans from a built-in dataset of 42 food items.
- Filter by all foods, vegetarian foods, or non-vegetarian foods.
- Set daily budget, maximum calories, and number of meals per day.
- Compare two approaches:
  - Greedy: picks foods by protein-per-rupee efficiency.
  - Dynamic Programming: searches for the best protein result within budget and calorie limits.
- View total cost, protein, calories, and meal-by-meal breakdowns.

## Project Structure

```text
CCC Project/
+-- backend/
|   +-- app.py
|   +-- requirements.txt
+-- frontend/
    +-- index.html
    +-- script.js
    +-- style.css
```

## Tech Stack

- Backend: Python, Flask, Flask-CORS
- Frontend: HTML, CSS, JavaScript
- API: REST endpoint returning JSON meal plan results

## Requirements

- Python 3.10 or newer
- A modern web browser

## Setup

1. Open a terminal in the project root.

2. Create and activate a virtual environment:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install backend dependencies:

```powershell
pip install -r requirements.txt
```

4. Start the Flask backend:

```powershell
python app.py
```

The backend runs at:

```text
http://127.0.0.1:5000
```

5. Open the frontend:

Open `frontend/index.html` in your browser.

## API Endpoints

### Health Check

```http
GET /health
```

Example response:

```json
{
  "status": "ok",
  "items": 42
}
```

### Generate Meal Plan

```http
POST /optimize
```

Request body:

```json
{
  "budget": 350,
  "max_calories": 1400,
  "meal_count": 3,
  "food_type": "all"
}
```

Accepted `food_type` values:

- `all`
- `veg`
- `non-veg`

Example response includes:

- Request constraints
- Greedy meal plan result
- Dynamic programming meal plan result
- Total cost, protein, and calories
- Items distributed into meals

## Usage Notes

- Budget must be greater than `0`.
- Maximum calories must be greater than `0`.
- Meal count must be between `1` and `6`.
- For fast optimization, budget is limited to `5000` and calories are limited to `6000`.
- The frontend expects the Flask backend to run on `http://127.0.0.1:5000`.

## Example Test Values

Try these values in the UI:

- Budget: `350`
- Meals per day: `3`
- Max calories: `1400`
- Food type: `All foods`

## How It Works

The backend filters food items by diet preference, then runs two planners:

- The greedy planner sorts items by protein efficiency and adds foods while budget and calories remain.
- The dynamic programming planner solves a constrained 0/1 knapsack-style problem to maximize total protein under the selected budget and calorie limit.

Selected foods are then distributed across meals so protein is reasonably balanced throughout the day.
# Smart-MealPlanner
# SmartMealPlanner
