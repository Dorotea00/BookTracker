document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll(".js-confirm-delete").forEach(function (form) {
        form.addEventListener("submit", function (event) {
            if (!window.confirm("Jeste li sigurni da želite obrisati ovaj zapis?")) {
                event.preventDefault();
            }
        });
    });
});
