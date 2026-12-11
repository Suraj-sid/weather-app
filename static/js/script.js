
// Get HTML elements
const themeToggle = document.getElementById("themeToggle");
const weatherForm = document.getElementById("weatherForm");
const submitBtn = document.getElementById("submitBtn");
const spinner = document.getElementById("spinner");
const btnText = document.getElementById("btnText");

// Update theme button icon
function updateToggleIcon() {
    const currentTheme =
        document.documentElement.getAttribute("data-theme");

    if (currentTheme === "dark") {
        themeToggle.textContent = "☀️";
    } else {
        themeToggle.textContent = "🌙";
    }
}

// Load saved theme
const savedTheme = localStorage.getItem("theme");

if (savedTheme) {
    document.documentElement.setAttribute("data-theme", savedTheme);
}

// Set initial theme icon
updateToggleIcon();

// Dark and light theme toggle
themeToggle.addEventListener("click", function () {

    const currentTheme =
        document.documentElement.getAttribute("data-theme");

    if (currentTheme === "dark") {
        document.documentElement.setAttribute("data-theme", "light");
        localStorage.setItem("theme", "light");
    } else {
        document.documentElement.setAttribute("data-theme", "dark");
        localStorage.setItem("theme", "dark");
    }

    updateToggleIcon();
});

// Loading spinner when submitting form
weatherForm.addEventListener("submit", function () {

    submitBtn.disabled = true;
    spinner.style.display = "inline-block";
    btnText.textContent = "Loading...";

});
