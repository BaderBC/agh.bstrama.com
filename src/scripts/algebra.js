// Postęp w lekcjach algebry (localStorage, osobno dla każdej przeglądarki).
const KEY = 'algebra-v1';
let state = { done: [] };
try {
  const s = JSON.parse(localStorage.getItem(KEY) || 'null');
  if (s && Array.isArray(s.done)) state = s;
} catch {}
const save = () => {
  try {
    localStorage.setItem(KEY, JSON.stringify(state));
  } catch {}
};

for (const row of document.querySelectorAll('[data-lesson-row]')) {
  row.classList.toggle('is-done', state.done.includes(row.dataset.lessonRow));
}

const doneBtn = document.querySelector('[data-done]');
if (doneBtn) {
  const id = doneBtn.dataset.done;
  const update = () => {
    const d = state.done.includes(id);
    doneBtn.textContent = d ? 'Przerobiona ✓' : 'Oznacz jako przerobioną';
    doneBtn.setAttribute('aria-pressed', String(d));
  };
  update();
  doneBtn.addEventListener('click', () => {
    state.done = state.done.includes(id) ? state.done.filter((x) => x !== id) : [...state.done, id];
    save();
    update();
  });
}

const toggle = document.querySelector('[data-toggle-cards]');
if (toggle) {
  toggle.addEventListener('click', () => {
    const cards = [...document.querySelectorAll('.fc')];
    const open = !cards.every((c) => c.open);
    cards.forEach((c) => (c.open = open));
    toggle.textContent = open ? 'Ukryj wszystkie odpowiedzi' : 'Pokaż wszystkie odpowiedzi';
  });
}
