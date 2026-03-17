document.addEventListener("DOMContentLoaded", function () {

document.getElementById("editForm").addEventListener("submit", function(e){

    e.preventDefault();

    let eventId = document.getElementById("event_id").value;

    let data = {
        title: document.getElementById("title").value,
        start_time: document.getElementById("start_time").value,
        end_time: document.getElementById("end_time").value,
        description: document.getElementById("description").value
    };

    fetch("/home/update_event/" + eventId, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(data => {
        alert(data.message);
        window.location.href = "/home/view_event";
    })
    .catch(error => {
        console.log(error);
        alert("Error updating event");
    });

});

});