function loadDashboardStats(){

    fetch("/dashboard/stats/")

    .then(response => response.json())

    .then(data=>{

        const total=document.getElementById("totalTasks");
        const completed=document.getElementById("completedTasks");
        const pending=document.getElementById("pendingTasks");
        const progress=document.getElementById("progressTasks");

        if(total){

            total.innerText=data.total;
            completed.innerText=data.completed;
            pending.innerText=data.pending;
            progress.innerText=data.progress+"%";

        }

    });

}

setInterval(loadDashboardStats,3000);

loadDashboardStats();
const searchBox=document.getElementById("liveSearch");

if(searchBox){

searchBox.addEventListener("keyup",function(){

clearTimeout(window.searchTimer);

window.searchTimer=setTimeout(function(){

document.querySelector("form").submit();

},400);

});

}