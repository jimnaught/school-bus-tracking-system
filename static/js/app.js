document.addEventListener("DOMContentLoaded", function () {
  const sidebar = document.getElementById("sidebar");
  const sidebarToggle = document.getElementById("sidebarToggle");
  const sidebarClose = document.getElementById("sidebarClose");
  const sidebarOverlay = document.getElementById("sidebarOverlay");

  if (!sidebar || !sidebarToggle) {
    return;
  }

  function openSidebar() {
    sidebar.classList.add("show");
    sidebar.classList.add("sidebar-open");

    if (sidebarOverlay) {
      sidebarOverlay.classList.add("overlay-visible");
    }

    document.body.classList.add("sidebar-mobile-open");
  }

  function closeSidebar() {
    sidebar.classList.remove("show");
    sidebar.classList.remove("sidebar-open");

    if (sidebarOverlay) {
      sidebarOverlay.classList.remove("overlay-visible");
    }

    document.body.classList.remove("sidebar-mobile-open");
  }

  function toggleSidebar() {
    if (sidebar.classList.contains("show")) {
      closeSidebar();
    } else {
      openSidebar();
    }
  }

  // Main sidebar toggle button
  sidebarToggle.addEventListener("click", function () {
    toggleSidebar();
  });

  // Close button inside the sidebar
  if (sidebarClose) {
    sidebarClose.addEventListener("click", function () {
      closeSidebar();
    });
  }

  // Close when clicking outside the sidebar
  if (sidebarOverlay) {
    sidebarOverlay.addEventListener("click", function () {
      closeSidebar();
    });
  }

  // Close sidebar after selecting a menu item on small screens
  const menuLinks = sidebar.querySelectorAll("a.menu-item");

  menuLinks.forEach(function (link) {
    link.addEventListener("click", function () {
      if (window.innerWidth <= 991.98) {
        closeSidebar();
      }
    });
  });

  // Reset mobile sidebar when returning to desktop
  window.addEventListener("resize", function () {
    if (window.innerWidth > 991.98) {
      closeSidebar();
    }
  });
});
