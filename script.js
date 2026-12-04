// Content and navigation remain usable without JavaScript.
document.querySelectorAll('footer > a:first-child').forEach(link => {
  const year = document.createElement('span');
  year.textContent = ` © ${new Date().getFullYear()}`;
  link.append(year);
});
const filters = document.querySelector('.project-filters');
if (filters) {
  const cards = [...document.querySelectorAll('.project-card')];
  filters.hidden = false;
  filters.addEventListener('click', event => {
    const button = event.target.closest('button[data-filter]');
    if (!button) return;
    filters.querySelectorAll('button').forEach(item => {
      const active = item === button;
      item.classList.toggle('active', active);
      item.setAttribute('aria-pressed', String(active));
    });
    let count = 0;
    cards.forEach(card => {
      card.hidden = button.dataset.filter !== 'all' && card.dataset.engine !== button.dataset.filter;
      if (card.hidden) card.querySelector('video').pause();
      else count++;
    });
    document.querySelector('#project-count').textContent = `${count} projects shown`;
  });
}
document.querySelectorAll('video').forEach(video => {
  video.addEventListener('play', () => {
    document.querySelectorAll('video').forEach(other => {
      if (other !== video) other.pause();
    });
  });
});
