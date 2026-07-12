document.addEventListener("DOMContentLoaded",function(){

const menu=document.getElementById("menu-button");

const sidebar=document.querySelector(".sidebar");

if(menu){

menu.onclick=function(){

sidebar.classList.toggle("active");

}

}

});