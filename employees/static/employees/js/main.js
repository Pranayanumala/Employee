function confirmDelete() {
    return confirm("Are you sure you want to delete this employee?");
}

// You can add more JS here later, like client-side filtering or sorting
// Example: simple highlight on row click
document.addEventListener("DOMContentLoaded", function () {
    const rows = document.querySelectorAll("#employeeTable tbody tr");
    rows.forEach(row => {
        row.addEventListener("click", () => {
            rows.forEach(r => r.classList.remove("row-selected"));
            row.classList.add("row-selected");
        });
    });
});
