const search = document.querySelector('#query');
const status = document.querySelector('#status');
const count = document.querySelector('#count');
const cards = Array.from(document.querySelectorAll('[data-card]'));
function filterRecords() {
    const terms = search.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    let visible = 0;
    for (const card of cards) {
        const matches = terms.every(term => card.textContent.toLowerCase().includes(term));
        card.hidden = !matches || (status.value !== '' && card.dataset.status !== status.value);
        if (!card.hidden) visible += 1;
    }
    count.textContent = visible === 1 ? '1 record' : `${visible} records`;
}
search.addEventListener('input', filterRecords);
status.addEventListener('change', filterRecords);
for (const anchor of document.querySelectorAll('a[href^="#record-"]')) {
    anchor.addEventListener('click', () => {
        const record = document.getElementById(anchor.hash.slice(1));
        if (record instanceof HTMLDetailsElement) record.open = true;
    });
}
