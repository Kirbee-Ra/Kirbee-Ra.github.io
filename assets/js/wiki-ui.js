(function () {
  "use strict";

  var sidebar = document.getElementById("wiki-sidebar");
  var main = document.getElementById("main-content");
  var content = document.querySelector(".wiki-content");
  var outline = document.querySelector(".wiki-outline");
  var toc = document.querySelector("[data-wiki-toc]");
  if (!sidebar || !main || !content || !outline || !toc) return;

  document.documentElement.classList.add("wiki-enhanced");
  var mobile = window.matchMedia("(max-width: 899px)");
  var wide = window.matchMedia("(min-width: 1280px)");
  var toggles = Array.from(document.querySelectorAll(".wiki-menu-toggle, .wiki-search-toggle"));
  var backdrop = document.querySelector(".wiki-menu-backdrop");
  var searchInput = sidebar.querySelector("input[type='search']");
  var restoreFocus;
  var menuOpen = false;

  function setMenu(open, focusSearch) {
    menuOpen = Boolean(open && mobile.matches);
    document.body.classList.toggle("wiki-menu-open", menuOpen);
    toggles.forEach(function (button) { button.setAttribute("aria-expanded", String(menuOpen)); });
    sidebar.setAttribute("aria-hidden", String(mobile.matches && !menuOpen));
    backdrop.hidden = !menuOpen;
    main.inert = menuOpen;
    outline.inert = menuOpen;
    if (menuOpen) {
      var active = sidebar.querySelector("a[aria-current='page']");
      if (focusSearch && searchInput) searchInput.focus();
      else if (active) active.focus();
      else if (searchInput) searchInput.focus();
    }
  }

  toggles.forEach(function (button) {
    button.addEventListener("click", function () {
      restoreFocus = button;
      var isSearch = button.classList.contains("wiki-search-toggle");
      if (menuOpen && isSearch) { if (searchInput) searchInput.focus(); return; }
      setMenu(!menuOpen, isSearch);
    });
  });
  backdrop.addEventListener("click", function () {
    setMenu(false);
    if (restoreFocus) restoreFocus.focus();
  });
  document.addEventListener("keydown", function (event) {
    if (!menuOpen) return;
    if (event.key === "Escape") {
      event.preventDefault();
      setMenu(false);
      if (restoreFocus) restoreFocus.focus();
    }
  });
  sidebar.addEventListener("click", function (event) {
    if (event.target.closest("a[href]") && mobile.matches) setMenu(false);
  });

  function normalPath(path) {
    try { path = decodeURI(path); } catch (error) { /* 잘못된 경로가 있어도 기존 링크는 변경하지 않습니다. */ }
    return path.replace(/\/index\.html$/, "/").replace(/\.md$/, ".html");
  }

  var currentPath = normalPath(window.location.pathname);
  document.querySelectorAll("[data-nav-link]").forEach(function (link) {
    var targetPath = normalPath(new URL(link.href, window.location.href).pathname);
    if (targetPath !== currentPath) return;
    link.setAttribute("aria-current", "page");
    var group = link.closest("[data-nav-group]");
    if (group) group.open = true;
  });

  var title = content.querySelector("h1");
  var breadcrumb = document.querySelector(".wiki-current-page");
  if (title && breadcrumb) breadcrumb.textContent = title.textContent.trim();

  // 기존 제목 ID를 사용하며 본문·수식·링크 주소는 유지합니다.
  var headings = Array.from(content.querySelectorAll("h1, h2, h3")).filter(function (heading) {
    return heading !== title && heading.textContent.trim() && heading.textContent.trim() !== "목차";
  });
  var tocList = toc.querySelector("ol");
  var tocEntries = [];
  headings.forEach(function (heading, index) {
    if (!heading.id) {
      var candidate = "wiki-heading-" + (index + 1);
      while (document.getElementById(candidate)) candidate += "-section";
      heading.id = candidate;
    }
    var item = document.createElement("li");
    var link = document.createElement("a");
    link.href = "#" + encodeURIComponent(heading.id);
    link.textContent = heading.textContent.trim();
    link.dataset.tocDepth = heading.tagName.slice(1);
    item.append(link);
    tocList.append(item);
    tocEntries.push({ heading: heading, link: link });
  });
  outline.hidden = tocEntries.length === 0;
  toc.open = wide.matches;

  function selectEntry(entry) {
    tocEntries.forEach(function (item) {
      if (item === entry) item.link.setAttribute("aria-current", "location");
      else item.link.removeAttribute("aria-current");
    });
  }
  if (tocEntries.length) selectEntry(tocEntries[0]);
  tocList.addEventListener("click", function (event) {
    var link = event.target.closest("a");
    var entry = tocEntries.find(function (item) { return item.link === link; });
    if (entry) selectEntry(entry);
  });

  // 스크롤 위치에 대응하는 제목을 화면 갱신 프레임마다 최대 한 번 갱신합니다.
  var scheduled = false;
  function updatePosition() {
    scheduled = false;
    var offset = document.querySelector(".wiki-topbar").getBoundingClientRect().height + 28;
    var selected = tocEntries[0];
    tocEntries.forEach(function (entry) {
      if (entry.heading.getBoundingClientRect().top <= offset) selected = entry;
    });
    if (selected) selectEntry(selected);
  }
  window.addEventListener("scroll", function () {
    if (scheduled) return;
    scheduled = true;
    window.requestAnimationFrame(updatePosition);
  }, { passive: true });
  updatePosition();

  // 표 영역만 가로 스크롤하여 페이지 전체가 넓어지는 것을 방지합니다.
  content.querySelectorAll("table").forEach(function (table) {
    if (table.parentElement.classList.contains("wiki-table-scroll")) return;
    var wrapper = document.createElement("div");
    wrapper.className = "wiki-table-scroll";
    wrapper.setAttribute("role", "region");
    wrapper.setAttribute("aria-label", "표");
    wrapper.tabIndex = 0;
    table.before(wrapper);
    wrapper.append(table);
  });

  function onMobileChange() { setMenu(false); }
  function onWideChange() { toc.open = wide.matches; }
  if (mobile.addEventListener) {
    mobile.addEventListener("change", onMobileChange);
    wide.addEventListener("change", onWideChange);
  } else {
    mobile.addListener(onMobileChange);
    wide.addListener(onWideChange);
  }
  setMenu(false);
}());
