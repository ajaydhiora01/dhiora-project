const API_URL = "http://127.0.0.1:8000/details";

// ADD RECORD
document.getElementById("cardForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const payload = {
        legacy_id: Number(document.getElementById("legacy_id").value),
        name: document.getElementById("name").value,
        age: Number(document.getElementById("age").value),
        aadhar: document.getElementById("aadhar").value,
        card_type: document.getElementById("card_type").value,
        status: document.getElementById("status").value
    };

    const response = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
    });

    if (response.ok) {
        alert("Record added successfully");
        loadData();
    } else {
        alert("Error adding record");
    }
});

// LOAD RECORDS
async function loadData() {
    const response = await fetch(API_URL);
    const data = await response.json();
    document.getElementById("output").textContent =
        JSON.stringify(data, null, 2);
}


// DELETE RECORD
async function deleteRecord() {
    const legacyId = document.getElementById("update_id").value;

    if (!legacyId) {
        alert("Please enter Legacy ID to delete");
        return;
    }

    const response = await fetch(`${API_URL}/${legacyId}`, {
        method: "DELETE"
    });

    if (response.ok) {
        alert("Record deleted successfully");
        loadData();
    } else {
        alert("Delete failed: Legacy ID not found");
    }
}
