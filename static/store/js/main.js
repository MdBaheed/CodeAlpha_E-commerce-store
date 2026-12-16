document.addEventListener("DOMContentLoaded", () => {
  // Mobile navigation toggle
  const navToggle = document.querySelector("[data-nav-toggle]");
  const navLinks = document.querySelector("[data-nav-links]");
  if (navToggle && navLinks) {
    navToggle.addEventListener("click", () => {
      const expanded = navLinks.classList.toggle("is-open");
      navToggle.setAttribute("aria-expanded", String(expanded));
    });
  }

  // Dismissible flash messages
  document.querySelectorAll("[data-alert-close]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const alertBox = btn.closest(".alert");
      if (alertBox) {
        alertBox.remove();
      }
    });
  });

  // Quantity stepper controls (server still validates all limits)
  document.querySelectorAll("[data-qty-control]").forEach((control) => {
    const input = control.querySelector("input[type='number']");
    const decBtn = control.querySelector("[data-qty-dec]");
    const incBtn = control.querySelector("[data-qty-inc]");
    if (!input) return;

    const min = parseInt(input.getAttribute("min") || "1", 10);
    const max = parseInt(input.getAttribute("max") || "99", 10);

    if (decBtn) {
      decBtn.addEventListener("click", () => {
        const current = parseInt(input.value || String(min), 10);
        input.value = String(Math.max(min, current - 1));
      });
    }

    if (incBtn) {
      incBtn.addEventListener("click", () => {
        const current = parseInt(input.value || String(min), 10);
        input.value = String(Math.min(max, current + 1));
      });
    }
  });

  // Prevent accidental double-submission on checkout
  const checkoutForm = document.querySelector("[data-checkout-form]");
  if (checkoutForm) {
    checkoutForm.addEventListener("submit", () => {
      const submitBtn = checkoutForm.querySelector("button[type='submit']");
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = "Placing Order...";
      }
    });
  }
});
