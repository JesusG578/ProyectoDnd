(() => {
  "use strict";

  const ICONS = {
    clases: `
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
        <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" />
      </svg>
    `,
    razas: `
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="12" cy="12" r="9" />
        <polygon points="15.5 8.5 13.7 13.7 8.5 15.5 10.3 10.3 15.5 8.5" />
      </svg>
    `,
    trasfondos: `
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
        <path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z" />
      </svg>
    `,
    dotes: `
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="12" cy="8.5" r="5.5" />
        <path d="M8.5 13.5 7 22l5-2.5L17 22l-1.5-8.5" />
      </svg>
    `,
    conjuros: `
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
        <path d="M12 3l1.9 5.6L19.5 10.5l-5.6 1.9L12 18l-1.9-5.6-5.6-1.9 5.6-1.9L12 3z" />
        <path d="M19 3v3" />
        <path d="M20.5 4.5h-3" />
      </svg>
    `,
    "equipo-armas": `
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
        <path d="M14.5 17.5 3 6V3h3l11.5 11.5" />
        <path d="M13 19l6-6" />
        <path d="M16 16l4 4" />
        <path d="M19 21l2-2" />
      </svg>
    `,
    "objetos-magicos": `
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
        <polygon points="6 3 18 3 22 9 12 21 2 9 6 3" />
        <line x1="2" y1="9" x2="22" y2="9" />
        <polyline points="12 21 8.5 9 12 3 15.5 9 12 21" />
      </svg>
    `,
  };

  const ARROW_UP_RIGHT = `
    <svg class="card-arrow" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      <line x1="7" y1="17" x2="17" y2="7" />
      <polyline points="8 7 17 7 17 16" />
    </svg>
  `;

  const CLOSE_ICON_SM = `
    <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true">
      <line x1="18" y1="6" x2="6" y2="18" />
      <line x1="6" y1="6" x2="18" y2="18" />
    </svg>
  `;

  const state = {
    sections: [],
    openWindows: [],
    activeWindowId: null,
    windowState: {},
    categoriesCatalog: null,
    categoriesModalOpen: false,
    categoriesSearch: "",
    listRequestToken: 0,
    detailRequestToken: 0,
    searchDebounceTimer: null,
  };

  const dom = {
    sidebar: document.getElementById("sidebar"),
    sidebarBackdrop: document.getElementById("sidebar-backdrop"),
    sidebarOpenBtn: document.getElementById("sidebar-open-btn"),
    sidebarCloseBtn: document.getElementById("sidebar-close-btn"),
    brandLink: document.getElementById("brand-link"),
    navManuales: document.getElementById("nav-manuales"),
    navManualesCount: document.getElementById("nav-manuales-count"),
    breadcrumbRoot: document.getElementById("breadcrumb-root"),
    breadcrumbSep: document.getElementById("breadcrumb-sep"),
    breadcrumbCurrent: document.getElementById("breadcrumb-current"),
    windowTabs: document.getElementById("window-tabs"),
    viewHub: document.getElementById("view-hub"),
    sectionsGrid: document.getElementById("sections-grid"),
    btnOpenCategories: document.getElementById("btn-open-categories"),
    viewWindow: document.getElementById("view-window"),
    windowIcon: document.getElementById("window-icon"),
    windowTitle: document.getElementById("window-title"),
    windowDescription: document.getElementById("window-description"),
    windowSearch: document.getElementById("window-search"),
    btnToggleFilters: document.getElementById("btn-toggle-filters"),
    filterCountBadge: document.getElementById("filter-count-badge"),
    windowCountPill: document.getElementById("window-count-pill"),
    filterModal: document.getElementById("filter-modal"),
    filterModalEyebrow: document.getElementById("filter-modal-eyebrow"),
    filterModalSearch: document.getElementById("filter-modal-search"),
    filterModalSummary: document.getElementById("filter-modal-summary"),
    btnFilterModalClose: document.getElementById("btn-filter-modal-close"),
    filterGroupsGrid: document.getElementById("filter-groups-grid"),
    btnPanelClear: document.getElementById("btn-panel-clear"),
    btnPanelClose: document.getElementById("btn-panel-close"),
    activeFiltersBar: document.getElementById("active-filters-bar"),
    activeFiltersChips: document.getElementById("active-filters-chips"),
    btnActiveClear: document.getElementById("btn-active-clear"),
    windowSplit: document.getElementById("window-split"),
    itemsList: document.getElementById("items-list"),
    itemsNoResults: document.getElementById("items-no-results"),
    btnClearFilters: document.getElementById("btn-clear-filters"),
    detailContent: document.getElementById("detail-content"),
    windowEmptyBody: document.getElementById("window-empty-body"),
    btnBackHub: document.getElementById("btn-back-hub"),
    btnCloseWindow: document.getElementById("btn-close-window"),
    emptyIcon: document.getElementById("empty-icon"),
    emptyTitle: document.getElementById("empty-title"),
    emptyText: document.getElementById("empty-text"),
    emptyFields: document.getElementById("empty-fields"),
    categoriesModal: document.getElementById("categories-modal"),
    btnCloseCategories: document.getElementById("btn-close-categories"),
    categoriesSearch: document.getElementById("categories-search"),
    categoriesTotalPill: document.getElementById("categories-total-pill"),
    categoriesModalBody: document.getElementById("categories-modal-body"),
  };

  function getSection(sectionId) {
    return state.sections.find((item) => item.id === sectionId) || null;
  }

  function ensureWindowState(sectionId) {
    if (!state.windowState[sectionId]) {
      state.windowState[sectionId] = {
        q: "",
        selectedCategories: new Set(),
        filterPanelOpen: false,
        filterSearch: "",
        filterGroups: [],
        activeFilters: [],
        items: [],
        selectedId: null,
        detailCache: {},
        loaded: false,
      };
    }
    return state.windowState[sectionId];
  }

  function getIconSvg(sectionId) {
    return ICONS[sectionId] || ICONS.clases;
  }

  function setMobileSidebar(isOpen) {
    dom.sidebar.classList.toggle("is-open", isOpen);
    dom.sidebarBackdrop.classList.toggle("is-visible", isOpen);
    dom.sidebarOpenBtn.setAttribute("aria-expanded", String(isOpen));
  }

  function syncHash(sectionId) {
    const targetHash = sectionId ? `#manuales/${sectionId}` : "#manuales";
    if (window.location.hash !== targetHash) {
      history.pushState(null, "", targetHash);
    }
  }

  function formatCountLabel(count) {
    if (count === 0) return "Pendiente";
    return count === 1 ? "1 registro" : `${count} registros`;
  }

  function openSectionWindow(sectionId, { updateHash = true, initialCategoryId = null } = {}) {
    const section = getSection(sectionId);
    if (!section) return;

    if (!state.openWindows.includes(sectionId)) {
      state.openWindows.push(sectionId);
    }
    state.activeWindowId = sectionId;

    const wState = ensureWindowState(sectionId);
    if (initialCategoryId) {
      wState.q = "";
      wState.selectedCategories = new Set([initialCategoryId]);
      wState.filterPanelOpen = false;
    }

    if (updateHash) {
      syncHash(sectionId);
    }

    setMobileSidebar(false);
    renderShell();
    loadActiveWindowData();
  }

  function showManualesHub({ updateHash = true } = {}) {
    state.activeWindowId = null;

    if (updateHash) {
      syncHash(null);
    }

    setMobileSidebar(false);
    renderShell();
  }

  function closeSectionWindow(sectionId) {
    const index = state.openWindows.indexOf(sectionId);
    if (index === -1) return;

    state.openWindows.splice(index, 1);
    delete state.windowState[sectionId];

    if (state.activeWindowId === sectionId) {
      const nextId =
        state.openWindows[index] || state.openWindows[index - 1] || null;
      state.activeWindowId = nextId;
      syncHash(nextId);
    }

    renderShell();
    if (state.activeWindowId) {
      loadActiveWindowData();
    }
  }

  // =========================================================================
  // Render del Shell (Breadcrumb, Tabs y Hub de Manuales)
  // =========================================================================

  function renderBreadcrumb() {
    const activeSection = getSection(state.activeWindowId);

    if (activeSection) {
      dom.breadcrumbRoot.classList.remove("is-current");
      dom.breadcrumbSep.hidden = false;
      dom.breadcrumbCurrent.hidden = false;
      dom.breadcrumbCurrent.textContent = activeSection.title;
      document.title = `${activeSection.title} · Manuales — ProyectoDnd`;
    } else {
      dom.breadcrumbRoot.classList.add("is-current");
      dom.breadcrumbSep.hidden = true;
      dom.breadcrumbCurrent.hidden = true;
      dom.breadcrumbCurrent.textContent = "";
      document.title = "ProyectoDnd — Manuales";
    }
  }

  function renderWindowTabs() {
    dom.windowTabs.innerHTML = "";

    state.openWindows.forEach((sectionId) => {
      const section = getSection(sectionId);
      if (!section) return;

      const isActive = state.activeWindowId === sectionId;
      const tab = document.createElement("div");
      tab.className = `window-tab${isActive ? " is-active" : ""}`;
      tab.setAttribute("role", "tab");
      tab.setAttribute("aria-selected", String(isActive));

      const labelBtn = document.createElement("button");
      labelBtn.type = "button";
      labelBtn.className = "window-tab-label";
      labelBtn.innerHTML = getIconSvg(section.id);

      const labelText = document.createElement("span");
      labelText.textContent = section.title;
      labelBtn.appendChild(labelText);
      labelBtn.addEventListener("click", () => openSectionWindow(section.id));

      const closeBtn = document.createElement("button");
      closeBtn.type = "button";
      closeBtn.className = "window-tab-close";
      closeBtn.setAttribute("aria-label", `Cerrar ventana ${section.title}`);
      closeBtn.innerHTML = CLOSE_ICON_SM;
      closeBtn.addEventListener("click", (event) => {
        event.stopPropagation();
        closeSectionWindow(section.id);
      });

      tab.appendChild(labelBtn);
      tab.appendChild(closeBtn);
      dom.windowTabs.appendChild(tab);
    });
  }

  function renderHubGrid() {
    dom.sectionsGrid.innerHTML = "";

    state.sections.forEach((section) => {
      const isOpen = state.openWindows.includes(section.id);
      const count = Number(section.count || 0);

      const card = document.createElement("button");
      card.type = "button";
      card.className = "section-card";
      card.setAttribute("aria-label", `Abrir ventana de ${section.title}`);

      const top = document.createElement("div");
      top.className = "card-top";

      const iconBox = document.createElement("div");
      iconBox.className = "card-icon-box";
      iconBox.setAttribute("aria-hidden", "true");
      iconBox.innerHTML = getIconSvg(section.id);

      const rightMeta = document.createElement("div");
      rightMeta.className = "card-right-meta";

      if (isOpen) {
        const openPill = document.createElement("span");
        openPill.className = "open-indicator";
        openPill.textContent = "Abierta";
        rightMeta.appendChild(openPill);
      }

      const arrowWrapper = document.createElement("span");
      arrowWrapper.innerHTML = ARROW_UP_RIGHT;
      rightMeta.appendChild(arrowWrapper.firstElementChild);

      top.appendChild(iconBox);
      top.appendChild(rightMeta);

      const title = document.createElement("h2");
      title.className = "card-title";
      title.textContent = section.title;

      const description = document.createElement("p");
      description.className = "card-description";
      description.textContent = section.description;

      const footer = document.createElement("div");
      footer.className = "card-footer";

      const countSpan = document.createElement("span");
      countSpan.className = `card-count${count > 0 ? " is-ready" : ""}`;
      countSpan.textContent = formatCountLabel(count);
      footer.appendChild(countSpan);

      card.appendChild(top);
      card.appendChild(title);
      card.appendChild(description);
      card.appendChild(footer);

      card.addEventListener("click", () => openSectionWindow(section.id));
      dom.sectionsGrid.appendChild(card);
    });
  }

  function renderShell() {
    dom.navManualesCount.textContent = String(state.sections.length);
    renderBreadcrumb();
    renderWindowTabs();
    renderHubGrid();

    const section = getSection(state.activeWindowId);
    if (!section) {
      dom.viewHub.hidden = false;
      dom.viewWindow.hidden = true;
      dom.filterModal.hidden = true;
      return;
    }

    dom.viewHub.hidden = true;
    dom.viewWindow.hidden = false;

    const wState = ensureWindowState(section.id);
    const iconMarkup = getIconSvg(section.id);

    dom.windowIcon.innerHTML = iconMarkup;
    dom.windowTitle.textContent = section.title;
    dom.windowDescription.textContent = section.description;
    dom.windowSearch.placeholder =
      section.search_placeholder || `Buscar en ${section.title}...`;
    dom.windowSearch.value = wState.q;

    const hasSectionRecords = Number(section.count || 0) > 0;
    if (!hasSectionRecords) {
      dom.btnToggleFilters.hidden = true;
      dom.filterModal.hidden = true;
      dom.activeFiltersBar.hidden = true;
      dom.windowSplit.hidden = true;
      dom.windowEmptyBody.hidden = false;
      dom.windowCountPill.textContent = "0 registros";

      dom.emptyIcon.innerHTML = iconMarkup;
      dom.emptyTitle.textContent = `Ventana de ${section.title} lista`;
      dom.emptyText.textContent =
        "La tabla y las categorías en SQLite ya están preparadas. En los siguientes pasos poblaremos esta sección desde el manual D&D 2024.";

      dom.emptyFields.innerHTML = "";
      (section.fields || []).forEach((fieldName) => {
        const pill = document.createElement("span");
        pill.className = "field-pill";
        pill.textContent = fieldName;
        dom.emptyFields.appendChild(pill);
      });
    } else {
      dom.windowEmptyBody.hidden = true;
      dom.windowSplit.hidden = false;
      renderFilterControls(wState);
      renderItemsList(section, wState);
    }
  }

  // =========================================================================
  // Filtros multi-check por categorías
  // =========================================================================

  function renderFilterControls(wState) {
    const section = getSection(state.activeWindowId);
    const groups = wState.filterGroups || [];
    const activeCount = wState.selectedCategories.size;
    const totalInSection = Number(section?.count || 0);
    const shownCount = wState.items.length;

    dom.btnToggleFilters.hidden = groups.length === 0;
    dom.btnToggleFilters.classList.toggle("is-open", wState.filterPanelOpen);
    dom.btnToggleFilters.classList.toggle("has-active", activeCount > 0);
    dom.btnToggleFilters.setAttribute("aria-expanded", String(wState.filterPanelOpen));

    dom.filterCountBadge.hidden = activeCount === 0;
    dom.filterCountBadge.textContent = String(activeCount);
    dom.btnPanelClear.disabled = activeCount === 0;

    dom.filterModal.hidden = !wState.filterPanelOpen || groups.length === 0;

    if (!dom.filterModal.hidden) {
      dom.filterModalEyebrow.textContent = section ? `Filtros · ${section.title}` : "Filtros";
      dom.filterModalSearch.value = wState.filterSearch || "";

      const summaryText =
        activeCount > 0 || wState.q
          ? `${shownCount} de ${totalInSection} registros`
          : `${totalInSection} registros disponibles`;
      dom.filterModalSummary.textContent = summaryText;

      dom.btnPanelClose.textContent =
        shownCount === 1 ? "Ver 1 resultado" : `Ver ${shownCount} resultados`;

      const filterTerm = (wState.filterSearch || "").trim().toLowerCase();
      dom.filterGroupsGrid.innerHTML = "";
      let renderedGroups = 0;

      groups.forEach((group) => {
        const visibleOptions = (group.options || []).filter((opt) => {
          if (!filterTerm) return true;
          return (
            opt.label.toLowerCase().includes(filterTerm) ||
            group.group_label.toLowerCase().includes(filterTerm)
          );
        });
        if (visibleOptions.length === 0) return;

        renderedGroups += 1;
        const box = document.createElement("div");
        box.className = "filter-group-box";

        const head = document.createElement("div");
        head.className = "filter-group-head";

        const title = document.createElement("span");
        title.className = "filter-group-title";
        title.textContent = group.group_label;
        head.appendChild(title);

        const modeTag = document.createElement("span");
        modeTag.className = "match-mode-tag";
        modeTag.textContent = group.match_mode === "all" ? "Todas (Y)" : "Cualquiera (O)";
        modeTag.title =
          group.match_mode === "all"
            ? "Los resultados deben cumplir todas las casillas marcadas en este grupo"
            : "Los resultados cumplen cualquiera de las casillas marcadas en este grupo";
        head.appendChild(modeTag);

        const list = document.createElement("div");
        list.className = "check-list";

        visibleOptions.forEach((opt) => {
          const label = document.createElement("label");
          label.className = "check-option";

          const left = document.createElement("span");
          left.className = "check-option-left";

          const input = document.createElement("input");
          input.type = "checkbox";
          input.className = "check-input";
          input.value = opt.id;
          input.checked = wState.selectedCategories.has(opt.id);
          input.addEventListener("change", () => {
            if (input.checked) {
              wState.selectedCategories.add(opt.id);
            } else {
              wState.selectedCategories.delete(opt.id);
            }
            loadActiveWindowData();
          });

          const text = document.createElement("span");
          text.className = "check-label";
          text.textContent = opt.label;

          left.appendChild(input);
          left.appendChild(text);

          const count = document.createElement("span");
          count.className = "check-count";
          count.textContent = String(opt.count);

          label.appendChild(left);
          label.appendChild(count);
          list.appendChild(label);
        });

        box.appendChild(head);
        box.appendChild(list);
        dom.filterGroupsGrid.appendChild(box);
      });

      if (renderedGroups === 0) {
        dom.filterGroupsGrid.innerHTML =
          '<div class="detail-placeholder">No hay filtros que coincidan con esa búsqueda.</div>';
      }
    }

    // Barra de chips activos removibles
    const activeItems = wState.activeFilters || [];
    dom.activeFiltersBar.hidden = activeItems.length === 0;
    dom.activeFiltersChips.innerHTML = "";

    activeItems.forEach((af) => {
      const chip = document.createElement("span");
      chip.className = "active-filter-chip";

      const grp = document.createElement("span");
      grp.className = "active-filter-group";
      grp.textContent = `${af.group_label}:`;

      const lbl = document.createElement("span");
      lbl.textContent = af.label;

      const removeBtn = document.createElement("button");
      removeBtn.type = "button";
      removeBtn.className = "active-filter-remove";
      removeBtn.setAttribute("aria-label", `Quitar filtro ${af.label}`);
      removeBtn.innerHTML = CLOSE_ICON_SM;
      removeBtn.addEventListener("click", () => {
        wState.selectedCategories.delete(af.id);
        loadActiveWindowData();
      });

      chip.appendChild(grp);
      chip.appendChild(lbl);
      chip.appendChild(removeBtn);
      dom.activeFiltersChips.appendChild(chip);
    });
  }

  function clearActiveWindowFilters({ clearSearch = false } = {}) {
    if (!state.activeWindowId) return;
    const wState = ensureWindowState(state.activeWindowId);
    wState.selectedCategories.clear();
    if (clearSearch) {
      wState.q = "";
      dom.windowSearch.value = "";
    }
    loadActiveWindowData();
  }

  // =========================================================================
  // Carga de datos y vista Master-Detail
  // =========================================================================

  async function loadActiveWindowData() {
    const section = getSection(state.activeWindowId);
    if (!section || Number(section.count || 0) === 0) return;

    const wState = ensureWindowState(section.id);
    const token = ++state.listRequestToken;

    const params = new URLSearchParams();
    if (wState.q.trim()) params.set("q", wState.q.trim());
    wState.selectedCategories.forEach((catId) => params.append("cat", catId));

    try {
      const response = await fetch(
        `/api/manuales/${encodeURIComponent(section.id)}?${params.toString()}`,
        { headers: { Accept: "application/json" } }
      );
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      const data = await response.json();
      if (token !== state.listRequestToken || state.activeWindowId !== section.id) {
        return;
      }

      wState.items = data.items || [];
      wState.filterGroups = data.filter_groups || [];
      wState.activeFilters = data.active_filters || [];
      wState.loaded = true;

      const selectedStillPresent = wState.items.some(
        (item) => item.id === wState.selectedId
      );
      if (!selectedStillPresent) {
        wState.selectedId = wState.items.length > 0 ? wState.items[0].id : null;
      }

      renderFilterControls(wState);
      renderItemsList(section, wState);

      if (wState.selectedId) {
        await loadItemDetail(section.id, wState.selectedId);
      } else {
        renderEmptyDetail();
      }
    } catch {
      if (token === state.listRequestToken) {
        dom.detailContent.innerHTML =
          '<div class="detail-placeholder">No se pudieron cargar los registros de esta sección.</div>';
      }
    }
  }

  function renderItemsList(section, wState) {
    const totalInSection = Number(section.count || 0);
    const shownCount = wState.items.length;

    if (wState.q || wState.selectedCategories.size > 0) {
      dom.windowCountPill.textContent = `${shownCount} de ${totalInSection}`;
    } else {
      dom.windowCountPill.textContent =
        shownCount === 1 ? "1 registro" : `${shownCount} registros`;
    }

    dom.itemsList.innerHTML = "";

    if (wState.loaded && shownCount === 0) {
      dom.itemsNoResults.hidden = false;
      return;
    }

    dom.itemsNoResults.hidden = true;

    wState.items.forEach((item) => {
      const isSelected = item.id === wState.selectedId;
      const row = document.createElement("button");
      row.type = "button";
      row.className = `item-row${isSelected ? " is-selected" : ""}`;
      row.setAttribute("role", "option");
      row.setAttribute("aria-selected", String(isSelected));
      row.dataset.itemId = item.id;

      const top = document.createElement("div");
      top.className = "item-row-top";

      const name = document.createElement("span");
      name.className = "item-row-name";
      name.textContent = item.name_es;
      top.appendChild(name);

      if (item.name_en && item.name_en.toLowerCase() !== item.name_es.toLowerCase()) {
        const en = document.createElement("span");
        en.className = "item-row-en";
        en.textContent = item.name_en;
        top.appendChild(en);
      }

      const badges = document.createElement("div");
      badges.className = "item-row-badges";
      (item.badges || []).slice(0, 3).forEach((badgeText) => {
        const badge = document.createElement("span");
        badge.className = "mini-badge";
        badge.textContent = badgeText;
        badges.appendChild(badge);
      });

      row.appendChild(top);
      row.appendChild(badges);

      row.addEventListener("click", () => {
        if (wState.selectedId === item.id) return;
        wState.selectedId = item.id;
        renderItemsList(section, wState);
        loadItemDetail(section.id, item.id);
      });

      dom.itemsList.appendChild(row);
    });
  }

  async function loadItemDetail(sectionId, itemId) {
    const wState = ensureWindowState(sectionId);
    if (wState.detailCache[itemId]) {
      renderItemDetail(sectionId, wState.detailCache[itemId]);
      return;
    }

    const token = ++state.detailRequestToken;
    try {
      const response = await fetch(
        `/api/manuales/${encodeURIComponent(sectionId)}/${encodeURIComponent(itemId)}`,
        { headers: { Accept: "application/json" } }
      );
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      const payload = await response.json();
      wState.detailCache[itemId] = payload.item;

      if (
        token === state.detailRequestToken &&
        state.activeWindowId === sectionId &&
        wState.selectedId === itemId
      ) {
        renderItemDetail(sectionId, payload.item);
      }
    } catch {
      if (token === state.detailRequestToken) {
        dom.detailContent.innerHTML =
          '<div class="detail-placeholder">Error al cargar el detalle del registro.</div>';
      }
    }
  }

  function renderEmptyDetail() {
    dom.detailContent.innerHTML =
      '<div class="detail-placeholder">Selecciona un elemento de la lista para ver su ficha completa.</div>';
  }

  // =========================================================================
  // Constructores seguros del Panel de Detalle
  // =========================================================================

  function createEl(tag, className, text) {
    const el = document.createElement(tag);
    if (className) el.className = className;
    if (text !== undefined && text !== null) el.textContent = String(text);
    return el;
  }

  function buildDetailHeader(eyebrow, title, subtitleEn, source, page) {
    const header = createEl("header", "detail-header");
    const left = createEl("div");
    left.appendChild(createEl("p", "detail-eyebrow", eyebrow));
    left.appendChild(createEl("h2", "detail-title", title));
    if (subtitleEn && subtitleEn.toLowerCase() !== title.toLowerCase()) {
      left.appendChild(createEl("p", "detail-en", subtitleEn));
    }
    header.appendChild(left);

    const sourceText = page ? `${source || "5e 2024"} · p. ${page}` : source || "5e 2024";
    header.appendChild(createEl("span", "source-badge", sourceText));
    return header;
  }

  function buildStatsGrid(stats) {
    const valid = stats.filter((s) => s.value !== undefined && s.value !== null && s.value !== "");
    if (valid.length === 0) return null;

    const grid = createEl("div", "stats-grid");
    valid.forEach((stat) => {
      const tile = createEl("div", "stat-tile");
      tile.appendChild(createEl("span", "stat-label", stat.label));
      tile.appendChild(createEl("span", "stat-value", stat.value));
      grid.appendChild(tile);
    });
    return grid;
  }

  function buildSectionBlock(title, contentNode) {
    const sec = createEl("section", "detail-section");
    sec.appendChild(createEl("h3", "detail-section-title", title));
    sec.appendChild(contentNode);
    return sec;
  }

  function buildParagraphsBlock(text) {
    const wrap = createEl("div", "detail-paragraphs");
    String(text || "")
      .split(/\n{2,}/)
      .map((p) => p.trim())
      .filter(Boolean)
      .forEach((para) => {
        wrap.appendChild(createEl("p", "detail-paragraph", para));
      });
    return wrap;
  }

  function renderItemDetail(sectionId, item) {
    dom.detailContent.innerHTML = "";
    const frag = document.createDocumentFragment();

    if (sectionId === "dotes") {
      frag.appendChild(
        buildDetailHeader(
          `Dote · ${item.category}`,
          item.name_es,
          item.name_en,
          item.source,
          item.page
        )
      );

      const stats = buildStatsGrid([
        { label: "Categoría", value: item.category },
        { label: "Prerrequisito", value: item.prerequisite || "Ninguno" },
        { label: "Repetible", value: item.repeatable ? "Sí" : "No" },
      ]);
      if (stats) frag.appendChild(stats);

      const list = createEl("div", "benefits-list");
      (item.benefits || []).forEach((benefit) => {
        const card = createEl("div", "benefit-card");
        card.appendChild(createEl("h4", "benefit-title", benefit.title));
        card.appendChild(createEl("p", "benefit-text", benefit.text));
        list.appendChild(card);
      });
      frag.appendChild(buildSectionBlock("Beneficios", list));
    } else if (sectionId === "equipo-armas") {
      const details = item.details || {};
      frag.appendChild(
        buildDetailHeader(
          `${item.kind} · ${item.subcategory}`,
          item.name_es,
          item.name_en,
          item.source,
          item.page
        )
      );

      if (item.kind === "Arma") {
        const stats = buildStatsGrid([
          { label: "Categoría", value: item.subcategory },
          { label: "Daño", value: `${details.damage} ${details.damage_type}` },
          { label: "Costo", value: item.cost_text || "—" },
          { label: "Peso", value: item.weight_text || "—" },
        ]);
        if (stats) frag.appendChild(stats);

        if (item.mastery) {
          const callout = createEl("div", "callout-box");
          callout.appendChild(
            createEl(
              "h4",
              "callout-title",
              `${item.mastery.name_es} (${item.mastery.name_en})`
            )
          );
          callout.appendChild(createEl("p", "callout-text", item.mastery.description));
          frag.appendChild(buildSectionBlock("Maestría de arma (2024)", callout));
        }

        const props = details.properties || [];
        const chips = createEl("div", "chip-list");
        if (props.length > 0) {
          props.forEach((prop) => chips.appendChild(createEl("span", "chip", prop)));
        } else {
          chips.appendChild(createEl("span", "chip", "Sin propiedades especiales"));
        }
        frag.appendChild(buildSectionBlock("Propiedades", chips));

        if (item.property_details && item.property_details.length > 0) {
          const propList = createEl("div", "benefits-list");
          item.property_details.forEach((pd) => {
            const card = createEl("div", "benefit-card");
            card.appendChild(
              createEl("h4", "benefit-title", `${pd.name_es} (${pd.name_en})`)
            );
            card.appendChild(createEl("p", "benefit-text", pd.description));
            propList.appendChild(card);
          });
          frag.appendChild(buildSectionBlock("Reglas de propiedades", propList));
        }
      } else if (item.kind === "Armadura") {
        const stats = buildStatsGrid([
          { label: "Clase de Armadura", value: details.armor_class },
          { label: "Fuerza mínima", value: details.strength_req || "—" },
          {
            label: "Sigilo",
            value: details.stealth_disadvantage ? "Desventaja" : "Normal",
          },
          { label: "Costo", value: item.cost_text || "—" },
          { label: "Peso", value: item.weight_text || "—" },
          {
            label: "Ponerse / Quitarse",
            value: `${details.don_time} / ${details.doff_time}`,
          },
        ]);
        if (stats) frag.appendChild(stats);

        if (item.description) {
          frag.appendChild(
            buildSectionBlock("Detalles", createEl("p", "detail-paragraph", item.description))
          );
        }
      } else if (item.kind === "Herramienta") {
        const stats = buildStatsGrid([
          { label: "Tipo", value: item.subcategory },
          { label: "Característica", value: details.ability },
          { label: "Costo", value: item.cost_text || "—" },
          { label: "Peso", value: item.weight_text || "—" },
        ]);
        if (stats) frag.appendChild(stats);

        if (details.utilize) {
          const callout = createEl("div", "callout-box");
          callout.appendChild(createEl("h4", "callout-title", "Acción de Utilizar"));
          callout.appendChild(createEl("p", "callout-text", details.utilize));
          frag.appendChild(buildSectionBlock("Uso en juego", callout));
        }

        if (details.craft && details.craft !== "—") {
          const card = createEl("div", "benefit-card");
          card.appendChild(createEl("p", "benefit-text", details.craft));
          frag.appendChild(buildSectionBlock("Objetos fabricables", card));
        }

        if (details.variants) {
          const card = createEl("div", "benefit-card");
          card.appendChild(createEl("p", "benefit-text", details.variants));
          frag.appendChild(buildSectionBlock("Variantes", card));
        }
      } else if (item.kind === "Equipo de Aventura") {
        const stats = buildStatsGrid([
          { label: "Categoría", value: item.subcategory },
          { label: "Costo", value: item.cost_text || "—" },
          { label: "Peso", value: item.weight_text || "—" },
        ]);
        if (stats) frag.appendChild(stats);

        if (item.description) {
          frag.appendChild(
            buildSectionBlock("Descripción", createEl("p", "detail-paragraph", item.description))
          );
        }

        if (details.contents && details.contents.length > 0) {
          const chips = createEl("div", "chip-list");
          details.contents.forEach((entry) =>
            chips.appendChild(createEl("span", "chip", entry))
          );
          frag.appendChild(buildSectionBlock("Contenido incluido", chips));
        }

        if (details.variants && details.variants.length > 0) {
          const table = createEl("table", "variants-table");
          const thead = document.createElement("thead");
          const headRow = document.createElement("tr");
          ["Variante", "Peso", "Costo"].forEach((col) =>
            headRow.appendChild(createEl("th", "", col))
          );
          thead.appendChild(headRow);
          table.appendChild(thead);

          const tbody = document.createElement("tbody");
          details.variants.forEach((variant) => {
            const tr = document.createElement("tr");
            const label = variant.note
              ? `${variant.name} — ${variant.note}`
              : variant.name;
            tr.appendChild(createEl("td", "", label));
            tr.appendChild(createEl("td", "", variant.weight || "—"));
            tr.appendChild(createEl("td", "", variant.cost || "—"));
            tbody.appendChild(tr);
          });
          table.appendChild(tbody);
          frag.appendChild(buildSectionBlock("Variantes", table));
        }
      } else {
        const statRows = [
          { label: "Tipo", value: item.subcategory },
          { label: "Costo", value: item.cost_text || "—" },
        ];
        if (item.weight_text && item.weight_text !== "—") {
          statRows.push({ label: "Peso", value: item.weight_text });
        }
        if (details.carry_capacity) {
          statRows.push({ label: "Capacidad de carga", value: details.carry_capacity });
        }
        if (details.speed) statRows.push({ label: "Velocidad", value: details.speed });
        if (details.crew !== undefined) statRows.push({ label: "Tripulación", value: details.crew });
        if (details.passengers !== undefined) {
          statRows.push({ label: "Pasajeros", value: details.passengers });
        }
        if (details.cargo) statRows.push({ label: "Carga", value: details.cargo });
        if (details.ac) statRows.push({ label: "CA", value: details.ac });
        if (details.hp) statRows.push({ label: "PG", value: details.hp });
        if (details.damage_threshold && details.damage_threshold !== "—") {
          statRows.push({ label: "Umbral de daño", value: details.damage_threshold });
        }

        const stats = buildStatsGrid(statRows);
        if (stats) frag.appendChild(stats);

        if (item.description) {
          frag.appendChild(
            buildSectionBlock("Descripción", createEl("p", "detail-paragraph", item.description))
          );
        }
      }
    } else if (sectionId === "conjuros") {
      const levelTitle = item.level === 0 ? "Truco" : `Nivel ${item.level}`;
      frag.appendChild(
        buildDetailHeader(
          `${levelTitle} · ${item.school}`,
          item.name_es,
          item.name_en,
          item.source,
          item.page
        )
      );

      if (item.concentration || item.ritual) {
        const flags = createEl("div", "spell-meta-badges");
        if (item.concentration) {
          flags.appendChild(createEl("span", "spell-flag-pill", "Concentración"));
        }
        if (item.ritual) {
          flags.appendChild(createEl("span", "spell-flag-pill", "Ritual"));
        }
        frag.appendChild(flags);
      }

      const stats = buildStatsGrid([
        { label: "Tiempo de lanzamiento", value: item.casting_time },
        { label: "Alcance", value: item.range_text },
        { label: "Componentes", value: item.components },
        { label: "Duración", value: item.duration },
      ]);
      if (stats) frag.appendChild(stats);

      if (item.material_desc) {
        const matCard = createEl("div", "benefit-card");
        matCard.appendChild(createEl("p", "benefit-text", item.material_desc));
        frag.appendChild(buildSectionBlock("Componente material (M)", matCard));
      }

      if (item.classes && item.classes.length > 0) {
        const classChips = createEl("div", "chip-list");
        item.classes.forEach((cid, idx) => {
          const label = (item.class_names && item.class_names[idx]) || cid;
          const btn = createEl("button", "chip-button", label);
          btn.type = "button";
          btn.title = `Filtrar conjuros de ${label}`;
          btn.addEventListener("click", () => {
            const wState = ensureWindowState("conjuros");
            wState.selectedCategories.add(`conjuros:class:${cid}`);
            loadActiveWindowData();
          });
          classChips.appendChild(btn);
        });
        frag.appendChild(buildSectionBlock("Listas de clase", classChips));
      }

      if (item.description) {
        frag.appendChild(
          buildSectionBlock("Descripción", buildParagraphsBlock(item.description))
        );
      }

      if (item.higher_levels) {
        const hlTitle =
          item.level === 0 ? "Mejora de truco" : "A niveles superiores";
        const cleanHl = item.higher_levels.replace(
          /^(?:Usando un espacio de conjuro de nivel superior\.|Mejora de truco\.)\s*/i,
          ""
        );
        const callout = createEl("div", "callout-box");
        callout.appendChild(createEl("h4", "callout-title", hlTitle));
        callout.appendChild(createEl("p", "callout-text", cleanHl));
        frag.appendChild(buildSectionBlock("Escalado", callout));
      }
    } else if (sectionId === "objetos-magicos") {
      frag.appendChild(
        buildDetailHeader(
          `Objeto Mágico · ${item.item_type}`,
          item.name_es,
          item.name_en,
          item.source,
          item.page
        )
      );

      const stats = buildStatsGrid([
        { label: "Tipo", value: item.item_type },
        { label: "Rareza", value: item.rarity },
        {
          label: "Sintonización",
          value: item.requires_attunement
            ? item.attunement_req || "Requerida"
            : "No requiere",
        },
        { label: "Costo de referencia", value: item.cost_text || "—" },
      ]);
      if (stats) frag.appendChild(stats);

      frag.appendChild(
        buildSectionBlock("Descripción", createEl("p", "detail-paragraph", item.description))
      );
    } else {
      frag.appendChild(
        buildDetailHeader(
          sectionId,
          item.name_es,
          item.name_en,
          item.source,
          item.page
        )
      );
      if (item.description) {
        frag.appendChild(
          buildSectionBlock("Descripción", createEl("p", "detail-paragraph", item.description))
        );
      }
    }

    // Categorías asignadas (clicables para filtrar al instante)
    if (item.categories && item.categories.length > 0) {
      const catChips = createEl("div", "chip-list");
      item.categories.forEach((cat) => {
        const btn = createEl("button", "chip-button", cat.label);
        btn.type = "button";
        btn.title = `Filtrar por ${cat.group_label}: ${cat.label}`;
        btn.addEventListener("click", () => {
          const wState = ensureWindowState(sectionId);
          wState.selectedCategories.add(cat.id);
          loadActiveWindowData();
        });
        catChips.appendChild(btn);
      });
      frag.appendChild(buildSectionBlock("Categorías (clic para filtrar)", catChips));
    }

    dom.detailContent.appendChild(frag);
  }

  // =========================================================================
  // Modal: Lista maestra de categorías
  // =========================================================================

  async function openCategoriesModal() {
    state.categoriesModalOpen = true;
    dom.categoriesModal.hidden = false;
    dom.categoriesSearch.value = state.categoriesSearch;

    if (!state.categoriesCatalog) {
      dom.categoriesModalBody.innerHTML =
        '<div class="detail-placeholder">Cargando lista de categorías...</div>';
      try {
        const response = await fetch("/api/manuales/categorias", {
          headers: { Accept: "application/json" },
        });
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const payload = await response.json();
        state.categoriesCatalog = payload.sections || [];
      } catch {
        dom.categoriesModalBody.innerHTML =
          '<div class="detail-placeholder">No se pudo cargar la lista de categorías.</div>';
        return;
      }
    }

    renderCategoriesModal();
    dom.categoriesSearch.focus();
  }

  function closeCategoriesModal() {
    state.categoriesModalOpen = false;
    dom.categoriesModal.hidden = true;
  }

  function renderCategoriesModal() {
    const sections = state.categoriesCatalog || [];
    const term = state.categoriesSearch.trim().toLowerCase();

    dom.categoriesModalBody.innerHTML = "";
    let visibleCount = 0;

    sections.forEach((sec) => {
      const filteredGroups = [];
      (sec.groups || []).forEach((grp) => {
        const matchingOptions = (grp.options || []).filter((opt) => {
          if (!term) return true;
          return (
            opt.label.toLowerCase().includes(term) ||
            grp.group_label.toLowerCase().includes(term) ||
            sec.section_title.toLowerCase().includes(term)
          );
        });
        if (matchingOptions.length > 0) {
          filteredGroups.push({ ...grp, options: matchingOptions });
          visibleCount += matchingOptions.length;
        }
      });

      if (filteredGroups.length === 0) return;

      const block = createEl("section", "cat-section-block");
      const header = createEl("div", "cat-section-header");
      header.appendChild(createEl("h3", "cat-section-title", sec.section_title));
      const secCount = filteredGroups.reduce((acc, g) => acc + g.options.length, 0);
      header.appendChild(createEl("span", "status-pill", `${secCount} categorías`));
      block.appendChild(header);

      const stack = createEl("div", "cat-groups-stack");
      filteredGroups.forEach((grp) => {
        const grpDiv = createEl("div");
        const modeHint = grp.match_mode === "all" ? " · Etiquetas combinables (Y)" : "";
        grpDiv.appendChild(
          createEl("h4", "cat-group-row-title", `${grp.group_label}${modeHint}`)
        );

        const pillsWrap = createEl("div", "cat-pills-wrap");
        grp.options.forEach((opt) => {
          const btn = createEl("button", "cat-pill-item");
          btn.type = "button";
          btn.disabled = opt.count === 0;
          btn.appendChild(createEl("span", "", opt.label));
          btn.appendChild(createEl("span", "cat-pill-count", String(opt.count)));

          if (opt.count > 0) {
            btn.title = `Abrir ${sec.section_title} filtrado por ${opt.label}`;
            btn.addEventListener("click", () => {
              closeCategoriesModal();
              openSectionWindow(sec.section_id, { initialCategoryId: opt.id });
            });
          } else {
            btn.title = "Categoría registrada (sección pendiente de datos)";
          }

          pillsWrap.appendChild(btn);
        });

        grpDiv.appendChild(pillsWrap);
        stack.appendChild(grpDiv);
      });

      block.appendChild(stack);
      dom.categoriesModalBody.appendChild(block);
    });

    dom.categoriesTotalPill.textContent =
      visibleCount === 1 ? "1 categoría" : `${visibleCount} categorías`;

    if (visibleCount === 0) {
      dom.categoriesModalBody.innerHTML =
        '<div class="detail-placeholder">No hay categorías que coincidan con esa búsqueda.</div>';
    }
  }

  // =========================================================================
  // Rutas y Eventos
  // =========================================================================

  function applyHashRoute() {
    const hash = window.location.hash.replace(/^#/, "");
    if (hash.startsWith("manuales/")) {
      const sectionId = hash.slice("manuales/".length);
      if (getSection(sectionId)) {
        openSectionWindow(sectionId, { updateHash: false });
        return;
      }
    }
    showManualesHub({ updateHash: false });
  }

  function bindEvents() {
    dom.navManuales.addEventListener("click", () => showManualesHub());
    dom.breadcrumbRoot.addEventListener("click", () => showManualesHub());
    dom.btnBackHub.addEventListener("click", () => showManualesHub());
    dom.brandLink.addEventListener("click", (event) => {
      event.preventDefault();
      showManualesHub();
    });

    dom.btnOpenCategories.addEventListener("click", openCategoriesModal);
    dom.btnCloseCategories.addEventListener("click", closeCategoriesModal);
    dom.categoriesModal.addEventListener("click", (event) => {
      if (event.target === dom.categoriesModal) {
        closeCategoriesModal();
      }
    });
    dom.categoriesSearch.addEventListener("input", (event) => {
      state.categoriesSearch = event.target.value;
      renderCategoriesModal();
    });

    dom.btnCloseWindow.addEventListener("click", () => {
      if (state.activeWindowId) {
        closeSectionWindow(state.activeWindowId);
      }
    });

    dom.btnToggleFilters.addEventListener("click", () => {
      if (!state.activeWindowId) return;
      const wState = ensureWindowState(state.activeWindowId);
      wState.filterPanelOpen = !wState.filterPanelOpen;
      renderFilterControls(wState);
      if (wState.filterPanelOpen) {
        dom.filterModalSearch.focus();
      }
    });

    const closeFilterModal = () => {
      if (!state.activeWindowId) return;
      const wState = ensureWindowState(state.activeWindowId);
      wState.filterPanelOpen = false;
      renderFilterControls(wState);
    };

    dom.btnPanelClose.addEventListener("click", closeFilterModal);
    dom.btnFilterModalClose.addEventListener("click", closeFilterModal);
    dom.filterModal.addEventListener("click", (event) => {
      if (event.target === dom.filterModal) {
        closeFilterModal();
      }
    });
    dom.filterModalSearch.addEventListener("input", (event) => {
      if (!state.activeWindowId) return;
      const wState = ensureWindowState(state.activeWindowId);
      wState.filterSearch = event.target.value;
      renderFilterControls(wState);
    });

    dom.btnPanelClear.addEventListener("click", () =>
      clearActiveWindowFilters({ clearSearch: false })
    );
    dom.btnActiveClear.addEventListener("click", () =>
      clearActiveWindowFilters({ clearSearch: false })
    );
    dom.btnClearFilters.addEventListener("click", () =>
      clearActiveWindowFilters({ clearSearch: true })
    );

    dom.windowSearch.addEventListener("input", (event) => {
      if (!state.activeWindowId) return;
      const wState = ensureWindowState(state.activeWindowId);
      wState.q = event.target.value;

      clearTimeout(state.searchDebounceTimer);
      state.searchDebounceTimer = setTimeout(() => {
        loadActiveWindowData();
      }, 140);
    });

    dom.sidebarOpenBtn.addEventListener("click", () => setMobileSidebar(true));
    dom.sidebarCloseBtn.addEventListener("click", () => setMobileSidebar(false));
    dom.sidebarBackdrop.addEventListener("click", () => setMobileSidebar(false));

    window.addEventListener("hashchange", applyHashRoute);
    window.addEventListener("popstate", applyHashRoute);

    window.addEventListener("keydown", (event) => {
      if (event.key === "Escape") {
        if (state.categoriesModalOpen) {
          closeCategoriesModal();
          return;
        }
        if (dom.sidebar.classList.contains("is-open")) {
          setMobileSidebar(false);
          return;
        }
        if (state.activeWindowId) {
          const wState = ensureWindowState(state.activeWindowId);
          if (wState.filterPanelOpen) {
            wState.filterPanelOpen = false;
            renderFilterControls(wState);
            return;
          }
        }
        if (document.activeElement === dom.windowSearch) {
          dom.windowSearch.blur();
          return;
        }
        if (state.activeWindowId) {
          showManualesHub();
        }
        return;
      }

      if (
        (event.key === "ArrowDown" || event.key === "ArrowUp") &&
        state.activeWindowId &&
        !state.categoriesModalOpen &&
        document.activeElement !== dom.windowSearch
      ) {
        const wState = ensureWindowState(state.activeWindowId);
        if (!wState.items.length || wState.filterPanelOpen) return;
        const idx = wState.items.findIndex((it) => it.id === wState.selectedId);
        const delta = event.key === "ArrowDown" ? 1 : -1;
        const nextIdx = Math.max(0, Math.min(wState.items.length - 1, idx + delta));
        if (nextIdx !== idx) {
          event.preventDefault();
          const nextItem = wState.items[nextIdx];
          wState.selectedId = nextItem.id;
          const section = getSection(state.activeWindowId);
          renderItemsList(section, wState);
          const selectedEl = dom.itemsList.querySelector(
            `[data-item-id="${CSS.escape(nextItem.id)}"]`
          );
          if (selectedEl) {
            selectedEl.scrollIntoView({ block: "nearest" });
          }
          loadItemDetail(state.activeWindowId, nextItem.id);
        }
      }
    });
  }

  async function loadSections() {
    const response = await fetch("/api/manuales/secciones", {
      headers: { Accept: "application/json" },
    });
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }
    const payload = await response.json();
    state.sections = payload.sections || [];
  }

  async function init() {
    bindEvents();
    try {
      await loadSections();
    } catch {
      state.sections = [];
    }
    applyHashRoute();
  }

  init();
})();
