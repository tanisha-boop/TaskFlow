document.addEventListener("DOMContentLoaded", function () {

    const button = document.getElementById("theme-toggle");

    const currentTheme = localStorage.getItem("theme");

    if (currentTheme === "dark") {

        document.body.classList.add("dark-mode");

        if (button) {
            button.innerHTML = "☀️ Light";
        }

    }

    if (button) {

        button.addEventListener("click", function () {

            document.body.classList.toggle("dark-mode");

            if (document.body.classList.contains("dark-mode")) {

                localStorage.setItem("theme", "dark");

                button.innerHTML = "☀️ Light";

            } else {

                localStorage.setItem("theme", "light");

                button.innerHTML = "🌙 Dark";

            }

        });

    }

});