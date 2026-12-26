{
  // Text shown under the device drawing for each target.
  const notes = {
    h2: 'A palladium layer catches hydrogen. The published device responds in 29 seconds to 10 ppm and detects down to 0.5 ppm at room temperature.',
    co2: 'Hexagonal boron nitride makes the surface selective to carbon dioxide. The response is 56% at 100 ppm, across a range of 1 to 100 ppm.',
    ray: 'A barium strontium titanate (BST) film traps charge when gamma rays pass through it, so the transistor works as a dosimeter.'
  };
  const device = document.querySelector('.device');
  const say = document.getElementById('say');
  const picks = device ? [...device.querySelectorAll('button')] : [];
  picks.forEach(b => b.addEventListener('click', () => {
    device.dataset.s = b.dataset.s;
    say.textContent = notes[b.dataset.s];
    picks.forEach(x => x.setAttribute('aria-pressed', x === b));
  }));

  // Publication filter.
  const filters = [...document.querySelectorAll('.filter button')];
  const pubs = [...document.querySelectorAll('.pubs li')];
  filters.forEach(b => b.addEventListener('click', () => {
    pubs.forEach(p => { p.hidden = b.dataset.f !== 'all' && !p.dataset.k.split(' ').includes(b.dataset.f); });
    filters.forEach(x => x.setAttribute('aria-pressed', x === b));
  }));
}
