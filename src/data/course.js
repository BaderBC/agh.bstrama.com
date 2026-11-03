import bhp from '../../content/content_bhp.json' with { type: 'json' };
import ergonomics from '../../content/content_ergo.json' with { type: 'json' };
import risk from '../../content/content_risk.json' with { type: 'json' };

export const courseData = {
  modules: [
    ...bhp.modules,
    ...ergonomics.modules,
    ...risk.modules,
  ],
  questions: [
    ...bhp.questions,
    ...ergonomics.questions,
    ...risk.questions,
  ],
  source: {
    title: 'Ergonomia i BHP — dr inż. Mariusz Kapusta, AGH',
    date: '2025-10-22',
    pages: 152,
  },
  revision: '2026-11-03-audit-2',
};
