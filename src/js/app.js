/*
 * app.js — site behaviour, no libraries.
 * Modules: LanguageSwitcher, MobileMenu, ContactForm, RevealAnimation.
 */

/* Returns the text for key in the page's current language, falling back to Kazakh. */
function t(key) {
  const dict = I18N[document.documentElement.lang] || I18N.kk;
  if (typeof dict[key] === "string") return dict[key];
  console.warn(`i18n: missing key "${key}"`);
  return typeof I18N.kk[key] === "string" ? I18N.kk[key] : key;
}

/* LanguageSwitcher: applies translations from I18N to the page. */
class LanguageSwitcher {
  constructor() {
    this.buttons = Array.from(document.querySelectorAll("[data-lang]"));
  }

  init() {
    this.buttons.forEach((btn) => {
      btn.addEventListener("click", () => this.setLanguage(btn.dataset.lang, true));
    });
    this.setLanguage(this.detectLanguage());
  }

  detectLanguage() {
    let saved = null;
    try {
      saved = localStorage.getItem("lang");
    } catch (e) {
      saved = null;
    }
    if (saved && I18N[saved]) return saved;
    const browser = (navigator.language || "kk").toLowerCase();
    if (I18N[browser]) return browser;
    const primary = browser.split("-")[0];
    if (I18N[primary]) return primary;
    return "kk";
  }

  /* persist is true only when the visitor pressed a language button (FR-14). */
  setLanguage(code, persist = false) {
    if (!I18N[code]) code = "kk";
    document.documentElement.lang = code;

    // Texts have different lengths in each language, so the layout above the
    // visitor reflows. Remember the section at the top of the screen and keep
    // it in the same place after the swap (AC-02).
    const anchor = this.findTopSection();
    const anchorOffset = anchor ? anchor.getBoundingClientRect().top : 0;

    document.querySelectorAll("[data-i18n]").forEach((el) => {
      el.textContent = t(el.getAttribute("data-i18n"));
    });

    document.querySelectorAll("[data-i18n-attr]").forEach((el) => {
      el.getAttribute("data-i18n-attr").split(",").forEach((pair) => {
        const [attr, key] = pair.split(":").map((s) => s.trim());
        if (attr && key) el.setAttribute(attr, t(key));
      });
    });

    // Pages other than the home page (e.g. 404.html) declare their own title keys
    // with <body data-meta-prefix="notfound.meta">.
    const prefix = document.body.dataset.metaPrefix;
    const titleKey = prefix ? `${prefix}Title` : "meta.title";
    const descriptionKey = prefix ? `${prefix}Description` : "meta.description";

    document.title = t(titleKey);
    const metaDescription = document.querySelector('meta[name="description"]');
    if (metaDescription) metaDescription.setAttribute("content", t(descriptionKey));

    this.buttons.forEach((btn) => {
      btn.setAttribute("aria-pressed", btn.dataset.lang === code ? "true" : "false");
    });

    if (anchor) {
      window.scrollBy(0, anchor.getBoundingClientRect().top - anchorOffset);
    }

    if (!persist) return;
    try {
      localStorage.setItem("lang", code);
    } catch (e) {
      /* localStorage unavailable: language just won't persist */
    }
  }

  /* Returns the last section whose top is at or above the middle of the viewport. */
  findTopSection() {
    if (window.scrollY === 0) return null;
    const sections = Array.from(document.querySelectorAll("main section"));
    let current = null;
    sections.forEach((section) => {
      if (section.getBoundingClientRect().top <= window.innerHeight / 2) current = section;
    });
    return current;
  }
}

/* MobileMenu: below 768px the nav toggles through the menu button. */
class MobileMenu {
  constructor() {
    this.button = document.querySelector('[data-testid="menu"]');
    this.nav = document.getElementById("site-nav");
    this.mediaQuery = window.matchMedia("(min-width: 768px)");
  }

  init() {
    if (!this.button || !this.nav) return;

    this.button.addEventListener("click", () => {
      this.isOpen() ? this.close() : this.open();
    });

    this.nav.addEventListener("click", (event) => {
      if (event.target.closest("a")) this.close();
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && this.isOpen()) {
        const focusWasInMenu = this.nav.contains(document.activeElement);
        this.close();
        if (focusWasInMenu) this.button.focus();
      }
    });

    this.mediaQuery.addEventListener("change", () => {
      const focusWasInMenu = this.nav.contains(document.activeElement);
      this.close();
      if (focusWasInMenu) this.button.focus();
    });
  }

  isOpen() {
    return this.nav.classList.contains("open");
  }

  open() {
    this.nav.classList.add("open");
    this.button.setAttribute("aria-expanded", "true");
    this.updateLabel("menu.close");
  }

  close() {
    this.nav.classList.remove("open");
    this.button.setAttribute("aria-expanded", "false");
    this.updateLabel("menu.open");
  }

  /* Keeps the hidden button text ("Open menu" / "Close menu") in the current language. */
  updateLabel(key) {
    const label = this.button.querySelector("[data-i18n]");
    if (!label) return;
    label.setAttribute("data-i18n", key);
    label.textContent = t(key);
  }
}

/* ContactForm: validates locally and opens the user's mail client. */
class ContactForm {
  constructor() {
    this.form = document.getElementById("contact-form");
    this.emailAddress = "ye_amanbek@kbtu.kz";
  }

  init() {
    if (!this.form) return;
    this.form.addEventListener("submit", (event) => {
      event.preventDefault();
      if (this.validate()) {
        const data = new FormData(this.form);
        const subject = `${t("form.subject")}: ${data.get("name")}`;
        const body = `${data.get("name")}\n${data.get("email") || ""}\n\n${data.get("message")}`;
        const url = `mailto:${this.emailAddress}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
        window.location.href = url;
      }
    });
  }

  validate() {
    const nameField = this.form.elements.name;
    const emailField = this.form.elements.email;
    const messageField = this.form.elements.message;

    const errors = [
      {
        field: nameField,
        valid: nameField.value.trim().length > 0,
        key: "form.errorName"
      },
      {
        field: emailField,
        valid: emailField.value.trim() === "" || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailField.value.trim()),
        key: "form.errorEmail"
      },
      {
        field: messageField,
        valid: messageField.value.trim().length >= 10,
        key: "form.errorMessage"
      }
    ];

    let firstInvalid = null;
    errors.forEach(({ field, valid, key }) => {
      const errorEl = document.getElementById(`${field.id}-error`);
      if (valid) {
        field.removeAttribute("aria-invalid");
        if (errorEl) {
          errorEl.hidden = true;
          errorEl.removeAttribute("data-i18n");
          errorEl.textContent = "";
        }
      } else {
        field.setAttribute("aria-invalid", "true");
        if (errorEl) {
          // data-i18n lets setLanguage re-translate a visible error (review R-01).
          errorEl.setAttribute("data-i18n", key);
          errorEl.textContent = t(key);
          errorEl.hidden = false;
        }
        if (!firstInvalid) firstInvalid = field;
      }
    });

    if (firstInvalid) {
      firstInvalid.focus();
      return false;
    }
    return true;
  }
}

/* RevealAnimation: sections fade in; disabled for reduced-motion users. */
class RevealAnimation {
  init() {
    const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const sections = document.querySelectorAll("main > section");

    if (prefersReducedMotion || !("IntersectionObserver" in window)) return;

    sections.forEach((section) => section.classList.add("reveal"));

    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("revealed");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1 });

    sections.forEach((section) => observer.observe(section));
  }
}

document.addEventListener("DOMContentLoaded", () => {
  new LanguageSwitcher().init();
  new MobileMenu().init();
  new ContactForm().init();
  new RevealAnimation().init();
});
