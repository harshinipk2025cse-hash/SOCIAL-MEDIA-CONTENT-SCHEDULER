
function schedulePost(){

let content = document.getElementById("content").value;
let platform = document.getElementById("platform").value;
let time = document.getElementById("time").value;

fetch("/schedule",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({content,platform,time})
})
.then(res=>res.json())
.then(data=>{
alert(data.message);
window.location.href="/posts";
});

}


function loadAnalytics(){

fetch("/get_analytics")
.then(res=>res.json())
.then(data=>{

if(document.getElementById("likes"))
document.getElementById("likes").innerText=data.likes;

if(document.getElementById("comments"))
document.getElementById("comments").innerText=data.comments;

if(document.getElementById("shares"))
document.getElementById("shares").innerText=data.shares;

if(document.getElementById("total"))
document.getElementById("total").innerText=data.total;

});

}

loadAnalytics();
setInterval(loadAnalytics,5000);