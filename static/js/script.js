
// ==================================
// INGREDIENT DATA
// ==================================


const vegetables = [
    // Vegetables
    { name: "Potato", emoji: "🥔" },
    { name: "Carrot", emoji: "🥕" },
    { name: "Capsicum", emoji: "🫑" },
    { name: "Broccoli", emoji: "🥦" },
    { name: "Spinach", emoji: "🥬" },
    { name: "Peas", emoji: "🟢" },
    { name: "Cauliflower", emoji: "🥦" },
    { name: "Eggplant", emoji: "🍆" },
    { name: "Cucumber", emoji: "🥒" },
    { name: "Cabbage", emoji: "🥬" },
    { name: "Okra", emoji: "🌿" },
    { name: "Corn", emoji: "🌽" },
    { name: "Mushroom", emoji: "🍄" },
    { name: "Radish", emoji: "🥕" },
    { name: "Pumpkin", emoji: "🎃" },
    { name: "Bitter Gourd", emoji: "🥒" },
    { name: "Bottle Gourd", emoji: "🥒" },
    { name: "Ridge Gourd", emoji: "🥒" },
    { name: "Turnip", emoji: "🥬" },
    { name: "Sweet Potato", emoji: "🍠" },
    { name: "Green Beans", emoji: "🫘" },

    // Daal
    { name: "Moong Dal", emoji: "🟡" },
    { name: "Masoor Dal", emoji: "🟠" },
    { name: "Chana Dal", emoji: "🟡" },
    { name: "Toor Dal", emoji: "🟡" },
    { name: "Urad Dal", emoji: "⚪" }
];



// ==================================
// DOM ELEMENTS
// ==================================

const ingredientsGrid =
    document.getElementById("ingredientsGrid");

const selectedList =
    document.getElementById("selectedList");

const selectionCount =
    document.getElementById("selectionCount");

const generateBtn =
    document.getElementById("generateBtn");

const clearBtn =
    document.getElementById("clearBtn");

const status =
    document.getElementById("status");

const recipeSection =
    document.getElementById("recipeSection");

const recipeContent =
    document.getElementById("recipeContent");


// ==================================
// SELECTED INGREDIENTS
// ==================================

const selectedIngredients = new Set();


// ==================================
// DISPLAY INGREDIENT BUTTONS
// ==================================

function displayIngredients() {

    ingredientsGrid.innerHTML = "";

    vegetables.forEach(vegetable => {

        const button = document.createElement("button");

        button.type = "button";

        button.className = "ingredient-btn";

        button.dataset.name = vegetable.name;

        button.setAttribute("aria-pressed", "false");

        button.innerHTML = `
            <span class="ingredient-emoji">
                ${vegetable.emoji}
            </span>

            <span>${vegetable.name}</span>
        `;

        button.addEventListener("click", () => {

            toggleIngredient(vegetable.name);

        });

        ingredientsGrid.appendChild(button);

    });

}


// ==================================
// TOGGLE INGREDIENT
// ==================================

function toggleIngredient(name) {

    if (selectedIngredients.has(name)) {

        selectedIngredients.delete(name);

    } else {

        if (selectedIngredients.size >= 12) {

            showStatus(
                "You can select a maximum of 12 ingredients.",
                true
            );

            return;
        }

        selectedIngredients.add(name);

    }

    updateSelectedIngredients();

    showStatus("");

}


// ==================================
// UPDATE SELECTED INGREDIENTS
// ==================================

function updateSelectedIngredients() {

    const buttons =
        document.querySelectorAll(".ingredient-btn");

    buttons.forEach(button => {

        const name = button.dataset.name;

        const isSelected =
            selectedIngredients.has(name);

        button.classList.toggle(
            "selected",
            isSelected
        );

        button.setAttribute(
            "aria-pressed",
            String(isSelected)
        );

    });


    selectionCount.textContent =
        `${selectedIngredients.size} Selected`;


    selectedList.innerHTML = "";


    if (selectedIngredients.size === 0) {

        selectedList.innerHTML = `
            <p class="empty-message">
                Your selected vegetables will appear here.
            </p>
        `;

        return;

    }


    selectedIngredients.forEach(name => {

        const vegetable =
            vegetables.find(item => item.name === name);

        const chip = document.createElement("span");

        chip.className = "selected-chip";

        const label = document.createElement("span");

        label.textContent =
            `${vegetable.emoji} ${vegetable.name}`;

        const removeButton =
            document.createElement("button");

        removeButton.type = "button";
        removeButton.className = "remove-chip";
        removeButton.textContent = "×";

        removeButton.setAttribute(
            "aria-label",
            `Remove ${name}`
        );

        removeButton.addEventListener("click", () => {

            toggleIngredient(name);

        });

        chip.appendChild(label);
        chip.appendChild(removeButton);

        selectedList.appendChild(chip);

    });

}


// ==================================
// CLEAR ALL INGREDIENTS
// ==================================

clearBtn.addEventListener("click", () => {

    selectedIngredients.clear();

    updateSelectedIngredients();

    showStatus("");

    recipeSection.hidden = true;

});


// ==================================
// SHOW STATUS
// ==================================

function showStatus(message, isError = false) {

    status.textContent = message;

    status.classList.toggle("error", isError);

}


// ==================================
// GENERATE AI RECIPE
// ==================================

generateBtn.addEventListener("click", async () => {

    const ingredients =
        Array.from(selectedIngredients);

    if (ingredients.length === 0) {

        showStatus(
            "Please select at least one vegetable first.",
            true
        );

        return;

    }


    generateBtn.disabled = true;

    generateBtn.textContent =
        "🤖 Creating Your Pakistani Recipe...";

    showStatus(
        "AI chef is preparing your delicious recipe. Please wait..."
    );

    recipeSection.hidden = true;


    try {

        const response = await fetch("/api/recipe", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                ingredients: ingredients
            })

        });


        const data = await response.json();


        if (!response.ok || !data.success) {

            throw new Error(
                data.error || "Recipe generation failed."
            );

        }


        // Display recipe safely as text

        recipeContent.textContent = data.recipe;

        recipeSection.hidden = false;

        showStatus(
            "Your Pakistani recipe is ready! Enjoy cooking! ❤️"
        );


        // Scroll to recipe

        recipeSection.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });


    } catch (error) {

        console.error("Recipe Error:", error);

        showStatus(
            error.message || "Something went wrong.",
            true
        );

    } finally {

        generateBtn.disabled = false;

        generateBtn.innerHTML = `
            <span>✨</span>
            Generate Pakistani Recipe
            <span class="button-arrow">→</span>
        `;

    }

});


// ==================================
// INITIALIZE APPLICATION
// ==================================

displayIngredients();

updateSelectedIngredients();

console.log("AI Veggie Recipe Bot initialized successfully!");
