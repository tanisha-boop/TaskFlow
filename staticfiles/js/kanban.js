let draggedCard = null;

const cards = document.querySelectorAll(".kanban-card");
const columns = document.querySelectorAll(".kanban-column");

function getCookie(name) {
    let cookieValue = null;

    if (document.cookie && document.cookie !== "") {

        const cookies = document.cookie.split(";");

        for (let cookie of cookies) {

            cookie = cookie.trim();

            if (cookie.startsWith(name + "=")) {

                cookieValue = decodeURIComponent(
                    cookie.substring(name.length + 1)
                );

                break;

            }

        }

    }

    return cookieValue;
}

cards.forEach(card => {

    card.addEventListener("dragstart", () => {

        draggedCard = card;

    });

});

columns.forEach(column => {

    column.addEventListener("dragover", event => {

        event.preventDefault();

    });

    column.addEventListener("drop", () => {

        column.appendChild(draggedCard);

        const taskId = draggedCard.dataset.task;
        const status = column.dataset.status;

        fetch("/kanban/update/", {

            method: "POST",

            headers: {

                "X-CSRFToken": getCookie("csrftoken"),

                "Content-Type":
                "application/x-www-form-urlencoded"

            },

            body:

            `task_id=${taskId}&status=${status}`

        })

        .then(response => response.json())

.then(data=>{

    console.log(data);

    if(typeof loadDashboardStats==="function"){

        loadDashboardStats();

    }

});

        });

    });

});