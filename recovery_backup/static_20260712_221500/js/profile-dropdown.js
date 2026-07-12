document.addEventListener("DOMContentLoaded", function () {

    const button = document.getElementById("profileButton");
    const menu = document.getElementById("profileMenu");

    if (button && menu) {

        button.addEventListener("click", function () {
            menu.classList.toggle("show");
        });

        document.addEventListener("click", function (event) {

            if (!button.contains(event.target) &&
                !menu.contains(event.target)) {

                menu.classList.remove("show");

            }

        });

    }

});