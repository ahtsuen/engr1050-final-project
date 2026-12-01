(() => {
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduceMotion || !("IntersectionObserver" in window)) return;

  const root = document.documentElement;
  root.classList.add("js");

  const revealTargets = [
    ...document.querySelectorAll(
      ".hardware-heading, .hardware-card, .interface-bridge, .software-window, .software-heading, .software-module, .next-step",
    ),
  ];
  const hardwareCards = document.querySelectorAll(".hardware-card");
  const softwareModules = document.querySelectorAll(".software-module");

  hardwareCards.forEach((card, index) => {
    card.dataset.reveal = "";
    card.style.setProperty("--reveal-delay", `${Math.min(index * 70, 280)}ms`);
  });
  softwareModules.forEach((module, index) => {
    module.dataset.reveal = "";
    module.style.setProperty("--reveal-delay", `${Math.min(index * 65, 260)}ms`);
  });
  document.querySelectorAll(".hardware-heading, .interface-bridge, .software-window, .software-heading, .next-step")
    .forEach((element) => { element.dataset.reveal = ""; });

  const revealObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add("is-visible");
      observer.unobserve(entry.target);
    });
  }, { threshold: 0.08, rootMargin: "0px 0px -8% 0px" });

  revealTargets.forEach((element) => revealObserver.observe(element));

  const titleObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      const heading = entry.target;
      const text = heading.textContent.trim();
      const reservedHeight = heading.getBoundingClientRect().height;
      observer.unobserve(heading);
      heading.setAttribute("aria-label", text);
      heading.style.minHeight = `${reservedHeight}px`;
      heading.textContent = "";
      heading.classList.add("is-typing");

      let character = 0;
      const typeNext = () => {
        character += 1;
        heading.textContent = text.slice(0, character);
        if (character < text.length) {
          window.setTimeout(typeNext, 34);
          return;
        }
        heading.classList.remove("is-typing");
        heading.classList.add("is-typed");
        heading.style.removeProperty("min-height");
      };
      typeNext();
    });
  }, { threshold: 0.6 });

  document.querySelectorAll("[data-typewriter]").forEach((heading) => titleObserver.observe(heading));

  const scanner = document.querySelector(".ascii-scanner");
  if (scanner && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    scanner.addEventListener("pointermove", (event) => {
      const bounds = scanner.getBoundingClientRect();
      const x = (event.clientX - bounds.left) / bounds.width - 0.5;
      const y = (event.clientY - bounds.top) / bounds.height - 0.5;
      scanner.style.setProperty("--rover-x", `${x * 12}px`);
      scanner.style.setProperty("--rover-y", `${y * 9}px`);
      scanner.style.setProperty("--rover-tilt", `${x * 12}deg`);
    });
    scanner.addEventListener("pointerleave", () => {
      scanner.style.setProperty("--rover-x", "0px");
      scanner.style.setProperty("--rover-y", "0px");
      scanner.style.setProperty("--rover-tilt", "0deg");
    });
  }

  const progressBar = document.querySelector("[data-page-progress]");
  const progressLabel = document.querySelector("[data-progress-label]");
  if (progressBar && progressLabel) {
    let updatePending = false;
    const updateProgress = () => {
      const scrollable = document.documentElement.scrollHeight - window.innerHeight;
      const progress = scrollable > 0 ? Math.min(window.scrollY / scrollable, 1) : 0;
      progressBar.style.transform = `scaleX(${progress})`;
      progressLabel.textContent = `${Math.round(progress * 100).toString().padStart(2, "0")}%`;
      updatePending = false;
    };
    const requestProgressUpdate = () => {
      if (updatePending) return;
      updatePending = true;
      window.requestAnimationFrame(updateProgress);
    };
    window.addEventListener("scroll", requestProgressUpdate, { passive: true });
    window.addEventListener("resize", requestProgressUpdate, { passive: true });
    updateProgress();
  }

  const wheels = [...document.querySelectorAll("[data-wheel]")];
  if (wheels.length) {
    const frames = ["(o)", "(@)", "(O)", "(@)"];
    let frame = 0;
    window.setInterval(() => {
      frame = (frame + 1) % frames.length;
      wheels.forEach((wheel) => { wheel.textContent = frames[frame]; });
    }, 170);
  }

  const portal = document.querySelector(".portal-warp");
  document.querySelectorAll("[data-portal-link]").forEach((link) => {
    link.addEventListener("click", (event) => {
      if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      const target = document.querySelector(link.hash);
      if (!target || !portal) return;

      portal.style.setProperty("--warp-x", `${event.clientX || window.innerWidth / 2}px`);
      portal.style.setProperty("--warp-y", `${event.clientY || window.innerHeight / 2}px`);
      portal.classList.remove("is-active");
      void portal.offsetWidth;
      portal.classList.add("is-active");
      window.setTimeout(() => portal.classList.remove("is-active"), 980);
    });
  });
})();
