 const deleteButtons = document.querySelectorAll(".del-btn");//select the perticular button in the loop

    deleteButtons.forEach(function (button) { //.forEach() =    loop over each button
        button.addEventListener("click", function () {

            const itemId = this.getAttribute("data-id"); //this.getAttribute("data-id") = get the item_id of the clicked button

            if (confirm("Are you sure you want to delete this event?")) {

                fetch("/event/delete/" + itemId, {
                    method: "DELETE"
                })
                .then(function (response) {
                    return response.json();
                })
                .then(function (data) {
                    alert(data.message);
                    location.reload();
                })
                .catch(function () {
                    alert("Something went wrong!"); //.catch() → if something goes wrong, alert user
                });

            }

        });
    });


