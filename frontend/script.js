const API_URL = "http://127.0.0.1:5000/optimize";

const form = document.getElementById("plannerForm");
const button = document.getElementById("generateButton");
const emptyState = document.getElementById("emptyState");
const results = document.getElementById("results");
const difference = document.getElementById("difference");
const summaryStrip = document.getElementById("summaryStrip");
const greedyMeals = document.getElementById("greedyMeals");
const dpMeals = document.getElementById("dpMeals");

function itemTemplate(item) {
  return `
    <div class="food-row">
      <div class="food-topline">
        <div class="food-name">${item.name}</div>
        <div class="quantity-badge">${item.quantity}</div>
      </div>
      <div class="food-stats">
        <span>${item.protein}g protein</span>
        <span>${item.calories} kcal</span>
        <span>Rs.${item.cost}</span>
      </div>
    </div>
  `;
}

function mealTemplate(meal) {
  return `
    <section class="meal-section">
      <div class="meal-heading">
        <h3>${meal.name}</h3>
        <span>${meal.total_protein}g protein | ${meal.total_calories} kcal</span>
      </div>
      <div class="items-list">
        ${meal.items.length ? meal.items.map(itemTemplate).join("") : `<div class="empty-meal">No item assigned</div>`}
      </div>
    </section>
  `;
}

function summaryTemplate(result) {
  return `
    <div class="summary-box">
      <span>Total Cost</span>
      <strong>Rs.${result.total_cost}</strong>
    </div>
    <div class="summary-box protein-box">
      <span>Daily Protein</span>
      <strong>${result.total_protein}g</strong>
    </div>
    <div class="summary-box">
      <span>Total Calories</span>
      <strong>${result.total_calories} kcal</strong>
    </div>
  `;
}

function renderMeals(container, result) {
  if (!result.meals.length || !result.items.length) {
    container.innerHTML = `<div class="error">No food item matched the current constraints.</div>`;
    return;
  }

  container.innerHTML = result.meals.map(mealTemplate).join("");
}

function renderComparison(data) {
  const proteinGap = data.dp.total_protein - data.greedy.total_protein;
  const gapText = proteinGap >= 0
    ? `DP gives ${proteinGap} more grams protein than Greedy.`
    : `Greedy gives ${Math.abs(proteinGap)} more grams protein than DP for these constraints.`;

  summaryStrip.innerHTML = summaryTemplate(data.dp);
  difference.textContent = `${gapText} DP stays within Rs.${data.constraints.budget} and ${data.constraints.max_calories} kcal.`;
  renderMeals(greedyMeals, data.greedy);
  renderMeals(dpMeals, data.dp);

  emptyState.classList.add("hidden");
  results.classList.remove("hidden");
}

function showError(message) {
  emptyState.classList.add("hidden");
  results.classList.remove("hidden");
  summaryStrip.innerHTML = "";
  difference.innerHTML = `<div class="error">${message}</div>`;
  greedyMeals.innerHTML = "";
  dpMeals.innerHTML = "";
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const formData = new FormData(form);
  const payload = {
    budget: Number(formData.get("budget")),
    meal_count: Number(formData.get("mealCount")),
    max_calories: Number(formData.get("maxCalories")),
    food_type: formData.get("foodType"),
  };

  button.disabled = true;
  button.textContent = "Generating...";

  try {
    const response = await fetch(API_URL, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(payload),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "Unable to generate a meal plan.");
    }

    renderComparison(data);
  } catch (error) {
    showError(`${error.message} Make sure the Flask backend is running on port 5000.`);
  } finally {
    button.disabled = false;
    button.textContent = "Generate Meal Plan";
  }
});
