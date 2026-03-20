document.addEventListener("DOMContentLoaded", function () {

    // Add Allocation
    document.getElementById("allocationForm").addEventListener("submit", function(e) {

        e.preventDefault();

        let formData = new FormData(this);

        fetch("/home/add_allocation", {
            method: "POST",
            body: formData
        })
        .then(res => res.json())
        .then(data => {
            alert(data.message);

            // AUTO RELOAD AFTER SUCCESS
            location.reload();
        })
        .catch(() => {
            alert("Error occurred");
        });

    });

});

//view allocation
function viewAllocation(){
    window.location.href = "/home/view_allocation";
}


//delete allocation
// delete allocation
function deleteAllocation(id) {

    let confirmDelete = confirm("Delete this allocation?");

    if (!confirmDelete) {
        return;
    }

    fetch(`/home/delete_allocation/${id}`, {
        method: "DELETE"
    })
    .then(res => res.json())
    .then(data => {
        alert(data.message);
        location.reload();
    })
    .catch(error => {
        console.error(error);
        alert("Error deleting allocation");
    });

}