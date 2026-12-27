p='index.html'
h=open(p,encoding='utf-8').read()
def rep(old,new,count=1):
    global h
    assert h.count(old)==count,(h.count(old),old[:90])
    h=h.replace(old,new)

# 1. markup: toggle after the grid
rep('''        <div class="projects-grid" id="projects-grid">
          <!-- Project cards rendered by JS -->
        </div>''',
'''        <div class="projects-grid" id="projects-grid">
          <!-- Project cards rendered by JS -->
        </div>

        <div class="projects-more" id="projects-more" hidden>
          <button type="button" class="projects-toggle" id="projects-toggle" aria-expanded="false">
            <span class="projects-toggle-text" data-i18n="projects.showAll">Show all projects</span>
            <span class="projects-toggle-count" id="projects-toggle-count"></span>
          </button>
        </div>''')

# 2. CSS after the projects-grid rule
rep('''    .projects-grid {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 24px;
    }''',
'''    .projects-grid {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 24px;
    }
    .project-card.is-limit-hidden { display: none; }
    .projects-more {
      display: flex;
      justify-content: center;
      margin-top: 30px;
    }
    .projects-toggle {
      padding: 0 0 2px;
      border: 0;
      border-bottom: 1px solid rgba(217,217,217,0.18);
      background: none;
      font-family: var(--font-sans);
      font-size: 13px;
      line-height: 20px;
      letter-spacing: 0.02em;
      color: var(--on-surface);
      cursor: pointer;
      transition: color var(--transition), border-color var(--transition);
    }
    .projects-toggle:hover {
      color: var(--primary);
      border-color: var(--border-strong);
    }
    .projects-toggle-count { color: var(--primary); }
    html[dir="rtl"] .projects-toggle { font-family: var(--font-ar); letter-spacing: 0; }''')

# 3. i18n
rep("        'projects.apk': 'Download APK',",
    "        'projects.apk': 'Download APK',\n        'projects.showAll': 'Show all projects',\n        'projects.showLess': 'Show fewer',")
rep("        'projects.apk': 'تحميل الـAPK',",
    "        'projects.apk': 'تحميل الـAPK',\n        'projects.showAll': 'اعرض كل المشاريع',\n        'projects.showLess': 'اعرض أقل',")

# 4. JS: limit logic inside applyFilter, plus refresh in applyLanguage
rep('''      projectsGrid.querySelectorAll('.project-card').forEach(card => {
        const match = filter === 'all' || card.dataset.category === filter;
        card.classList.toggle('is-hidden', !match);
      });
      updateProjectsCount();''',
'''      projectsGrid.querySelectorAll('.project-card').forEach(card => {
        const match = filter === 'all' || card.dataset.category === filter;
        card.classList.toggle('is-hidden', !match);
      });
      projectsExpanded = false;
      applyProjectsLimit();
      updateProjectsCount();''')

rep('''    function updateProjectsCount() {''',
'''    const PROJECT_LIMIT = 5;
    let projectsExpanded = false;
    const projectsMore = document.getElementById('projects-more');
    const projectsToggle = document.getElementById('projects-toggle');
    const projectsToggleText = projectsToggle.querySelector('.projects-toggle-text');
    const projectsToggleCount = document.getElementById('projects-toggle-count');

    function applyProjectsLimit() {
      const cards = Array.from(projectsGrid.querySelectorAll('.project-card'));
      let shown = 0;
      cards.forEach(card => {
        const match = !card.classList.contains('is-hidden');
        if (!match) { card.classList.remove('is-limit-hidden'); return; }
        shown += 1;
        card.classList.toggle('is-limit-hidden', !projectsExpanded && shown > PROJECT_LIMIT);
      });
      const total = shown;
      if (projectsMore) projectsMore.hidden = total <= PROJECT_LIMIT;
      if (projectsToggle) {
        projectsToggle.setAttribute('aria-expanded', projectsExpanded ? 'true' : 'false');
        projectsToggleText.textContent = projectsExpanded ? t('projects.showLess') : t('projects.showAll');
        projectsToggleCount.textContent = projectsExpanded ? '' : '(' + total + ')';
      }
    }

    if (projectsToggle) {
      projectsToggle.addEventListener('click', () => {
        projectsExpanded = !projectsExpanded;
        applyProjectsLimit();
        if (!projectsExpanded) {
          document.getElementById('projects').scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
      });
    }

    function updateProjectsCount() {''')

# 5. keep the toggle label in the current language
rep('''      // Keep the service card list toggles in the current language
      refreshServiceListToggles();''',
'''      // Keep the service card list toggles in the current language
      refreshServiceListToggles();
      applyProjectsLimit();''')

open(p,'w',encoding='utf-8').write(h)
print('ok',len(h))
