// The Portfolio's name: the portrait sits on the letters and hops to the one the pointer is over, and each
// letter gives under its weight. Nothing moves until the pointer does, and without this script (or with
// reduced motion) the portrait simply stays where the stylesheet puts it.
const stage = document.querySelector<HTMLElement>("[data-name-stage]");
const cat = stage?.querySelector<HTMLElement>("[data-name-cat]");
const baseline = stage?.querySelector<HTMLElement>("[data-name-baseline]");
const letters = [...(stage?.querySelectorAll<HTMLElement>("[data-name-letter]") ?? [])];

if (stage && cat && baseline && letters.length > 0) {
  const stageElement = stage;
  const catElement = cat;
  const baselineElement = baseline;
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  // Lengths are in the name's own em, so a resize needs no new numbers.
  const REST = 0.05; // how far the letter under the cat stays pressed
  const STIFFNESS = 420;
  const DAMPING = 17;

  interface Letter {
    element: HTMLElement;
    center: number;
    top: number;
    y: number;
    velocity: number;
  }

  let spots: Letter[] = [];
  let home = { x: 0, top: 0 };
  let seat = Number(stageElement.dataset.nameSeat ?? 0);
  let wanted = seat;
  let hop: { from: number; to: number; start: number; duration: number; height: number } | null =
    null;
  let lean = 0;
  let frame = 0;
  let previousTime = 0;

  function measure() {
    const em = Number.parseFloat(getComputedStyle(stageElement).fontSize);
    const origin = stageElement.getBoundingClientRect();
    const context = document.createElement("canvas").getContext("2d");
    if (!context || em === 0) return false;
    const { fontFamily, fontWeight } = getComputedStyle(stageElement);
    context.font = `${fontWeight} 200px ${fontFamily}`;
    const floor = baselineElement.getBoundingClientRect().bottom - origin.top;

    spots = letters.map((element, index) => {
      // offsetLeft ignores the transform, so a letter can be measured while it moves.
      const center = element.offsetLeft + element.offsetWidth / 2;
      const ascent = context.measureText(element.textContent ?? "").actualBoundingBoxAscent / 200;
      return {
        element,
        center: center / em,
        top: floor / em - ascent,
        y: spots[index]?.y ?? (index === seat ? REST : 0),
        velocity: spots[index]?.velocity ?? 0,
      };
    });
    home = {
      x: (catElement.offsetLeft + catElement.offsetWidth / 2) / em,
      top: (catElement.offsetTop + catElement.offsetHeight) / em,
    };
    return true;
  }

  function startHop(to: number, now: number) {
    const from = spots[seat];
    const target = spots[to];
    if (!from || !target) return;
    const distance = Math.abs(target.center - from.center);
    hop = {
      from: seat,
      to,
      start: now,
      duration: 260 + Math.min(distance, 3) * 90,
      height: 0.18 + Math.min(distance, 3) * 0.05,
    };
    // Pushing off kicks the letter down for a moment.
    from.velocity += 0.9;
  }

  function step(now: number) {
    const seconds = Math.min((now - previousTime) / 1000, 1 / 30);
    previousTime = now;

    let x: number;
    let bottom: number;
    let scaleY = 1;

    if (hop) {
      const progress = Math.min((now - hop.start) / hop.duration, 1);
      const from = spots[hop.from]!;
      const to = spots[hop.to]!;
      x = from.center + (to.center - from.center) * progress;
      const ground = from.top + (to.top - from.top) * progress;
      bottom = ground - hop.height * 4 * progress * (1 - progress);
      lean = (to.center - from.center) * 7 * Math.sin(progress * Math.PI);
      scaleY = 1 + 0.06 * Math.sin(progress * Math.PI);
      if (progress === 1) {
        seat = hop.to;
        to.velocity += 2.1;
        hop = null;
      }
    } else {
      x = spots[seat]!.center;
      bottom = spots[seat]!.top + spots[seat]!.y;
      lean = 0;
      // Landing squashes the cat by as much as its letter is still giving way.
      scaleY = 1 - Math.max(0, Math.min(spots[seat]!.velocity * 0.05, 0.1));
    }

    let moving = hop !== null;
    for (const [index, spot] of spots.entries()) {
      const target = !hop && index === seat ? REST : 0;
      spot.velocity += (STIFFNESS * (target - spot.y) - DAMPING * spot.velocity) * seconds;
      spot.y += spot.velocity * seconds;
      if (Math.abs(spot.velocity) > 0.004 || Math.abs(target - spot.y) > 0.0008) moving = true;
      else {
        spot.y = target;
        spot.velocity = 0;
      }
      spot.element.style.transform = `translateY(${spot.y.toFixed(4)}em)`;
    }

    catElement.style.transform = `translate(${(x - home.x).toFixed(4)}em, ${(bottom - home.top).toFixed(4)}em) rotate(${lean.toFixed(2)}deg) scaleY(${scaleY.toFixed(3)})`;

    if (!hop && wanted !== seat) {
      startHop(wanted, now);
      moving = true;
    }
    frame = moving ? requestAnimationFrame(step) : 0;
  }

  function wake() {
    if (frame) return;
    previousTime = performance.now();
    frame = requestAnimationFrame(step);
  }

  function letterAt(clientX: number) {
    const em = Number.parseFloat(getComputedStyle(stageElement).fontSize);
    const x = (clientX - stageElement.getBoundingClientRect().left) / em;
    let nearest = 0;
    for (const [index, spot] of spots.entries()) {
      if (Math.abs(spot.center - x) < Math.abs(spots[nearest]!.center - x)) nearest = index;
    }
    return nearest;
  }

  function goTo(event: PointerEvent) {
    if (reducedMotion.matches || (spots.length === 0 && !measure())) return;
    wanted = letterAt(event.clientX);
    if (event.type === "pointerdown" && wanted === seat && !hop) startHop(seat, performance.now());
    if (wanted !== seat || hop) wake();
  }

  stageElement.addEventListener("pointermove", (event) => {
    if (event.pointerType === "mouse") goTo(event);
  });
  stageElement.addEventListener("pointerdown", goTo);

  // The letters' widths change once the web font arrives; before the first move there is nothing to redo.
  void document.fonts.ready.then(() => {
    if (spots.length > 0) measure();
  });
}
