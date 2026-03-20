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
    .then(data => { //It is a callback function inside a Promise

        // show alert message
        alert(data.message)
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
            method:"DELETE"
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
document.addEventListener("DOMContentLoaded", function () {

    let form = document.getElementById("editForm");

    if (form) {

        form.addEventListener("submit", function (e) {

            e.preventDefault(); // stop reload

            // get values
            let event_id = document.getElementById("event_id").value;
            let title = document.getElementById("title").value;
            let start_time = document.getElementById("start_time").value;
            let end_time = document.getElementById("end_time").value;
            let description = document.getElementById("description").value;

            // send JSON data
            fetch(`/home/update_event/${event_id}`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },   
                body: JSON.stringify({
                    title: title,
                    start_time: start_time,
                    end_time: end_time,
                    description: description
                })
            })
            .then(res => res.json())
            .then(data => {

                alert(data.message);

                if (data.message.includes("success")) {
                    window.location.href = "/home/view_event";
                }

            })
            .catch((error) => {
                console.log(error);
                alert("Error updating event");
            });

        });

    }

});



