const cards = document.querySelectorAll(".kanban-card");

cards.forEach(card => {

    card.addEventListener("dragstart", () => {

        console.log("Dragging", card.dataset.task);

    });

});