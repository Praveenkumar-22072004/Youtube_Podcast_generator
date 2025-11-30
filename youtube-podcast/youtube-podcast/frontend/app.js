document.addEventListener('DOMContentLoaded', () => {
  const form = document.querySelector('form[data-role="topic-form"]');
  const topicInput = document.querySelector('input[name="topic"]');

  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const topic = (topicInput?.value || '').trim();
      if (!topic) return;
      // Persist for the result page
      localStorage.setItem('podcast_topic', topic);
      // Navigate to the result page (static)
      window.location.href = 'result.html';
    });
  }

  // On the result page, hydrate UI
  const resultRoot = document.querySelector('[data-page="result"]');
  if (resultRoot) {
    const outTopic = document.querySelector('[data-bind="topic"]');
    const linkInput = document.querySelector('input[name="yt_link"]');
    const openBtn = document.querySelector('a[data-action="open"]');
    const copyBtn = document.querySelector('button[data-action="copy"]');

    const topic = localStorage.getItem('podcast_topic') || '';
    if (outTopic) outTopic.textContent = topic || '—';

    // Restore saved link if any
    const saved = localStorage.getItem('yt_link') || '';
    if (linkInput) linkInput.value = saved;
    updateActions(saved);

    linkInput?.addEventListener('input', () => {
      const v = linkInput.value.trim();
      localStorage.setItem('yt_link', v);
      updateActions(v);
    });

    openBtn?.addEventListener('click', (e) => {
      const v = (linkInput?.value || '').trim();
      if (!v) {
        e.preventDefault();
      }
    });

    copyBtn?.addEventListener('click', async () => {
      const v = (linkInput?.value || '').trim();
      if (!v) return;
      try {
        await navigator.clipboard.writeText(v);
        copyBtn.textContent = 'Copied!';
        setTimeout(() => (copyBtn.textContent = 'Copy link'), 1200);
      } catch {
        copyBtn.textContent = 'Copy failed';
        setTimeout(() => (copyBtn.textContent = 'Copy link'), 1200);
      }
    });

    function updateActions(v) {
      const valid = /^https?:\/\//i.test(v);
      if (openBtn) {
        openBtn.href = valid ? v : '#';
        openBtn.setAttribute('aria-disabled', valid ? 'false' : 'true');
        openBtn.classList.toggle('disabled', !valid);
      }
    }
  }
});
