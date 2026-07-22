let draggedCard = null;
let originalColumn = null;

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

        originalColumn = card.parentElement;

        card.classList.add("dragging");

    });


    card.addEventListener("dragend", () => {

        card.classList.remove("dragging");

    });

});

columns.forEach(column => {


    column.addEventListener("dragover", event => {

        event.preventDefault();

        column.classList.add("drag-over");

    });


    column.addEventListener("dragleave", () => {

        column.classList.remove("drag-over");

    });


    column.addEventListener("drop", () => {


        column.classList.remove("drag-over");


        if(!draggedCard){

            return;

        }


        column.appendChild(draggedCard);


        const taskId = draggedCard.dataset.task;

        const status = column.dataset.status;



        fetch("/kanban/update/", {


            method:"POST",


            headers:{


                "X-CSRFToken":getCookie("csrftoken"),


                "Content-Type":

                "application/x-www-form-urlencoded"


            },


            body:

            `task_id=${taskId}&status=${status}`


        })


        .then(response => response.json())


        .then(data=>{


            console.log(data);


            showToast(
                "Task updated successfully"
            );


            if(typeof loadDashboardStats==="function"){

                loadDashboardStats();

            }


        })


        .catch(error=>{


            console.log(error);


            originalColumn.appendChild(draggedCard);


        });


    });


});

function showToast(message){


    const toast=document.createElement("div");


    toast.className="kanban-toast";


    toast.innerHTML=message;


    document.body.appendChild(toast);



    setTimeout(()=>{


        toast.remove();


    },2500);


}