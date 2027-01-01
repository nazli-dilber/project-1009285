document.querySelectorAll(".delete-form").forEach(function (form) {
    form.addEventListener("submit", function (event) {
        if (!confirm("Are you sure you want to delete this entry?")) {
            event.preventDefault();
        }
    });
});