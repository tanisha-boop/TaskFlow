document.addEventListener("DOMContentLoaded", function () {

    const sidebar = document.querySelector(".sidebar");
    const content = document.querySelector(".content-area");
    const menuButton = document.getElementById("menu-button");

    if (!sidebar || !content || !menuButton) return;

    function updateSidebar() {

        if (sidebar.classList.contains("collapsed")) {

            content.style.marginLeft = "80px";
            content.style.width = "calc(100% - 80px)";

        } else {

            content.style.marginLeft = "260px";
            content.style.width = "calc(100% - 260px)";

        }

    }

    if (localStorage.getItem("sidebar") === "collapsed") {
        sidebar.classList.add("collapsed");
    }

    updateSidebar();

    menuButton.addEventListener("click", function () {

        sidebar.classList.toggle("collapsed");

        if (sidebar.classList.contains("collapsed")) {
            localStorage.setItem("sidebar", "collapsed");
        } else {
            localStorage.setItem("sidebar", "expanded");
        }

        updateSidebar();

    });

});