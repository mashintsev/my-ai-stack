export const categoryLabels = {
  tools: 'Инструменты',
  frameworks: 'Фреймворки',
  agents: 'Агенты',
  orchestration: 'Оркестрация',
  asdlc: 'AI в SDLC',
  practices: 'Практики',
};

export const statusLabels = {
  adopted: 'Используем',
  evaluating: 'Оцениваем',
  candidate: 'Кандидат',
  hold: 'Отложено',
  rejected: 'Отклонено',
  retired: 'Выведено',
};

export function formatDate(value) {
  const date = new Date(value + 'T00:00:00Z');
  return Number.isNaN(date.getTime()) ? value : new Intl.DateTimeFormat('ru-RU', {
    day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC',
  }).format(date);
}
