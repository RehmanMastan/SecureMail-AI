
document.addEventListener("DOMContentLoaded", function () {
    console.log("Email Threat Detection website loaded!");

    const year = document.getElementById("year");

    if (year) {
        year.textContent = new Date().getFullYear();
    }
});
