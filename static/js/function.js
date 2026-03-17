document.addEventListener("DOMContentLoaded", function(){  //Wait until the HTML page is fully loaded before running the script.

let form = document.getElementById("eventForm");

if(form){ //If the page does not contain eventForm, the script will not crash

form.addEventListener("submit", function(e){

    e.preventDefault();

    let formData = new FormData(form); //FormData is a built-in browser API class used to collect and send HTML form data easily.
    fetch("/home/add_event",{
        method:"POST",
        body: formData
    })
    .then(res => res.json())
    .then(data => {

        // show alert message
        alert(data.message);

        // if success redirect to home
        if(data.message.includes("success")){
            window.location.href = "/home";
        }

    })
    .catch(error=>{
        console.log(error);
        alert("Error adding event");
    });

});

}

});


// DELETE EVENT
function deleteEvent(button){

    let eventId = button.value;

    if(confirm("Delete this event?")){

        fetch("/home/delete_event/" + eventId,{
            method:"POST"
        })
        .then(res=>res.json())
        .then(data=>{
            alert(data.message);
            location.reload();
        });

    }

}


// OPEN EDIT PAGE
function editEvent(eventId){

    window.location.href = "/home/edit_event/" + eventId;

}

//edit event
document.getElementById("editForm").addEventListener("submit", function(e){

e.preventDefault();

let eventId = document.getElementById("event_id").value;

let data = {
title: document.getElementById("title").value,
start_time: document.getElementById("start_time").value,
end_time: document.getElementById("end_time").value,
description: document.getElementById("description").value
};

fetch("/home/update_event/" + eventId,{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body: JSON.stringify(data)
})
.then(res=>res.json())
.then(data=>{
alert(data.message);
window.location.href="/home/view_event";
});

});



