document.getElementById("contactForm").addEventListener("submit", function(event) {
    event.preventDefault();

    let name = document.getElementById("name").value.trim();
    let email = document.getElementById("email").value.trim();
    let message = document.getElementById("message").value.trim();

    // Backend URL
    let backendURL = "http://127.0.0.1:5000/submit";

    fetch(backendURL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, email, message })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("response").innerText = data.message;
        if (data.status === "success") {
            document.getElementById("contactForm").reset();
        }
    })
    .catch(error => {
        document.getElementById("response").innerText = "Error sending message ❌";
        console.error(error);
    });
});
