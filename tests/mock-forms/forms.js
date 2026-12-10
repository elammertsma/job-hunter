// Mock form behavior. Nothing is sent anywhere: submitting only shows a
// confirmation block on the same page.
document.addEventListener("DOMContentLoaded", () => {
  const form = document.querySelector("form");
  if (!form) return;
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const box = document.getElementById("confirmation");
    if (box) {
      box.style.display = "block";
      box.scrollIntoView();
    }
    form.style.display = "none";
  });
});
