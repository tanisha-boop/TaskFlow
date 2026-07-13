let draggedCard = null;

const cards = document.querySelectorAll(".kanban-card");
const columns = document.querySelectorAll(".kanban-column");

cards.forEach(card => {

    card.addEventListener("dragstart", () => {

        draggedCard = card;

    });

});

columns.forEach(column => {

    column.addEventListener("dragover", (event) => {

        event.preventDefault();

    });

    column.addEventListener("drop", () => {

        column.appendChild(draggedCard);

    });

});