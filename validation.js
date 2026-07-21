/* =========================================================
   MERIDIAN PARTNERS — shared validation engine
   Applies the standing requirements to every form site-wide:
     - all fields mandatory
     - Name: alphabetic only
     - Number/Phone: numeric only, max 10 digits
     - Email: real format validation
     - Password: 8+ chars, upper, lower, digit, special char
   Any new form only needs data-validate="type" on each field.
   ========================================================= */

const Validators = {
  name: {
    test: (v) => /^[A-Za-z\s]+$/.test(v.trim()),
    empty: "Please enter your name.",
    invalid: "Name should contain letters only — no numbers or symbols."
  },
  email: {
    test: (v) => /^[^\s@]+@[^\s@.]+(\.[^\s@.]+)+$/.test(v.trim()),
    empty: "Please enter your email address.",
    invalid: "Please enter a valid email address."
  },
  phone: {
    test: (v) => /^[0-9]{1,10}$/.test(v.trim()),
    empty: "Please enter your phone number.",
    invalid: "Phone number must contain digits only (up to 10)."
  },
  password: {
    test: (v) =>
      v.length >= 8 &&
      /[A-Z]/.test(v) &&
      /[a-z]/.test(v) &&
      /[0-9]/.test(v) &&
      /[^A-Za-z0-9]/.test(v),
    empty: "Please enter a password.",
    invalid: "Password doesn't meet the requirements below."
  },
  confirmPassword: {
    test: (v, form) => v === form.querySelector('[data-validate="password"]').value,
    empty: "Please confirm your password.",
    invalid: "Passwords do not match."
  },
  text: {
    test: (v) => v.trim().length > 0,
    empty: "This field is required.",
    invalid: "This field is required."
  }
};

function fieldLabel(field) {
  const label = field.closest(".field")?.querySelector("label");
  return label ? label.textContent.replace("*", "").trim() : "This field";
}

function showError(field, message) {
  field.setAttribute("aria-invalid", "true");
  const err = field.closest(".field")?.querySelector(".field-error");
  if (err) {
    err.textContent = message;
    err.classList.add("show");
  }
}

function clearError(field) {
  field.removeAttribute("aria-invalid");
  const err = field.closest(".field")?.querySelector(".field-error");
  if (err) {
    err.textContent = "";
    err.classList.remove("show");
  }
}

function validateField(field, form) {
  const type = field.dataset.validate;
  const rule = Validators[type] || Validators.text;
  const value = field.value;

  if (!value || value.trim() === "") {
    showError(field, rule.empty);
    return false;
  }
  if (!rule.test(value, form)) {
    showError(field, rule.invalid);
    return false;
  }
  clearError(field);
  return true;
}

function updatePasswordRules(field) {
  const rulesBox = field.closest(".field")?.querySelector(".pw-rules");
  if (!rulesBox) return;
  const v = field.value;
  const checks = {
    len: v.length >= 8,
    upper: /[A-Z]/.test(v),
    lower: /[a-z]/.test(v),
    digit: /[0-9]/.test(v),
    special: /[^A-Za-z0-9]/.test(v)
  };
  Object.keys(checks).forEach((key) => {
    const li = rulesBox.querySelector(`[data-rule="${key}"]`);
    if (li) li.classList.toggle("met", checks[key]);
  });
}

/* Live input constraints — block invalid characters as the user types */
function attachInputConstraints(field) {
  const type = field.dataset.validate;
  if (type === "name") {
    field.addEventListener("input", () => {
      field.value = field.value.replace(/[^A-Za-z\s]/g, "");
    });
  }
  if (type === "phone") {
    field.addEventListener("input", () => {
      field.value = field.value.replace(/[^0-9]/g, "").slice(0, 10);
    });
  }
  if (type === "password") {
    field.addEventListener("input", () => updatePasswordRules(field));
  }
}

function bindForm(form, onSuccess) {
  const fields = form.querySelectorAll("[data-validate]");
  const banner = form.querySelector(".form-banner");

  fields.forEach((field) => {
    attachInputConstraints(field);
    field.addEventListener("blur", () => validateField(field, form));
    field.addEventListener("input", () => {
      if (field.getAttribute("aria-invalid") === "true") validateField(field, form);
    });
  });

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    let allValid = true;
    fields.forEach((field) => {
      const ok = validateField(field, form);
      if (!ok) allValid = false;
    });

    if (!allValid) {
      if (banner) {
        banner.textContent = "Please fix the highlighted fields before continuing.";
        banner.classList.remove("success");
        banner.classList.add("error", "show");
      }
      const firstInvalid = form.querySelector('[aria-invalid="true"]');
      if (firstInvalid) firstInvalid.focus();
      return;
    }

    if (banner) {
      banner.classList.remove("error");
      banner.classList.add("success", "show");
    }
    if (typeof onSuccess === "function") onSuccess(form);
  });
}

/* ============ Go Back / Back to Home / Log Out (site-wide) ============ */
function goBack() {
  if (window.history.length > 1) {
    window.history.back();
  } else {
    window.location.href = "index.html";
  }
}

function logOut() {
  // Clear any client-side session state here before redirecting.
  localStorage.removeItem("meridian_session");
  window.location.href = "login.html";
}

function handleSubscription(event) {
  event.preventDefault();
  const form = event.target;
  const successMsg = form.nextElementSibling;
  
  if (form && successMsg) {
    form.style.display = 'none';
    successMsg.style.display = 'flex';
    setTimeout(() => {
      successMsg.style.opacity = '1';
      successMsg.style.transform = 'translateY(0)';
    }, 50);
  }
}

function toggleMobileMenu() {
  const drawer = document.getElementById('mobileDrawer');
  const overlay = document.getElementById('mobileOverlay');
  if (!drawer || !overlay) return;
  const isOpen = drawer.classList.contains('open');
  
  if (isOpen) {
    drawer.classList.remove('open');
    overlay.classList.remove('open');
    document.body.classList.remove('menu-open'); // unlock scroll
    setTimeout(() => { overlay.style.display = 'none'; }, 450);
  } else {
    // Mark current page as active in drawer
    const currentPage = window.location.pathname.split('/').pop() || 'index.html';
    drawer.querySelectorAll('.drawer-nav-link').forEach(link => {
      const href = link.getAttribute('href');
      if (href === currentPage || (currentPage === '' && href === 'index.html') ||
          (currentPage === '#top' && href === '#top')) {
        link.classList.add('active');
      } else {
        link.classList.remove('active');
      }
    });
    overlay.style.display = 'block';
    document.body.classList.add('menu-open'); // lock scroll & prevent shift
    setTimeout(() => {
      drawer.classList.add('open');
      overlay.classList.add('open');
    }, 10);
  }
}

function toggleDashSidebar() {
  const sidebar = document.querySelector('.dash-sidebar');
  const overlay = document.getElementById('dashOverlay');
  if (!sidebar || !overlay) return;
  const isOpen = sidebar.classList.contains('open');
  
  if (isOpen) {
    sidebar.classList.remove('open');
    overlay.classList.remove('open');
    setTimeout(() => { overlay.style.display = 'none'; }, 400);
  } else {
    overlay.style.display = 'block';
    setTimeout(() => {
      sidebar.classList.add('open');
      overlay.classList.add('open');
    }, 10);
  }
}

