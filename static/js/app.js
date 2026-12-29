document.addEventListener("DOMContentLoaded", () => {
  const role = document.getElementById("role-select");
  const company = document.getElementById("company-field");
  if (role && company) {
    const update = () => company.classList.toggle("hidden", role.value !== "employer");
    role.addEventListener("change", update); update();
  }
});