//Add resource
function addResource() {
    // get values from form
    let resource_name = document.getElementById("resource_name").value;
    let resource_type = document.getElementById("resource_type").value;

    // simple validation
    if (!resource_name || !resource_type) {
        alert("All fields are required");
        return;
    }

    // create form data 
    let formData = new FormData();
    formData.append("resource_name", resource_name);
    formData.append("resource_type", resource_type);

    // send POST request to Flask API
    fetch("/home/add_resource", {
        method: "POST",
        body: formData
    })
    .then(res => res.json())
    .then(data => {
        alert(data.message);                     // show success message
        document.getElementById("resourceForm").reset();  // clear form
    })
    .catch(err => {
        alert("Something went wrong");
        console.error(err);
    });
}

//delete resource

function deleteResource(resource_id) {
    if (!confirm("Are you sure you want to delete this resource?")) {
        return; // User clicked "No"
    }

    fetch(`/home/delete_resource/${resource_id}`, {
        method: "DELETE"
    })
    .then(res => {
        if (!res.ok) {
            throw new Error("Server returned an error");
        }
        return res.json();
    })
    .then(data => {
        alert(data.message);
        // Reload the page to reflect changes
        window.location.reload();
    })
    .catch(err => {
        alert("Error: Could not delete the resource.");
        console.error("Delete Error:", err);
    });
}


//view edit 
function editResource(resource_id){
    window.location.href = `/home/edit_resource/${resource_id}`;
}


//update edit page
function updateResource(e){
    e.preventDefault();

    const resource_id = document.getElementById("resource_id").value;
    const resource_name = document.getElementById("resource_name").value;
    const resource_type = document.getElementById("resource_type").value;

    if(!resource_name || !resource_type){
        alert("Please fill all fields");
        return;
    }

    const formData = new FormData();
    formData.append("resource_name", resource_name);
    formData.append("resource_type", resource_type);

    fetch(`/home/update_resource/${resource_id}`,{
        method:"POST",
        body: formData
    })
    .then(res => res.json())
    .then(data=>{
        alert(data.message);
        window.location.href="/home/view_resource";
    })
    .catch(err=>{
        alert("Error updating resource");
        console.error(err);
    });
}
