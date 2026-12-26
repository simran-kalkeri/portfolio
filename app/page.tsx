"use client";
// The portfolio as a reading room. Projects are books on two shelves; pulling one out opens it.
// An open book is also an address (?project=<slug>), so every project can be linked to.
import { useEffect, useRef, useState, useSyncExternalStore } from "react";
import { books, booksUsing, shelves, type Book } from "../lib/books";
import { bySlug } from "../lib/project-catalog";
import { profile, skillGroups } from "../lib/portfolio-data";
import { readingList } from "../lib/reading-list";
import { createReader, spineMarkup, type Reader } from "../components/library/reader";
import { Cat, Clock, Lamp, Pictures, Plant, Tea, useLamp, Window } from "../components/library/room";
import { Librarian } from "../components/library/librarian";
import { BELL } from "../components/library/room-art";

const PHONE = "(max-width: 760px)";
const usePhone = () => useSyncExternalStore((notify) => { const m = matchMedia(PHONE); m.addEventListener("change", notify); return () => m.removeEventListener("change", notify); }, () => matchMedia(PHONE).matches, () => false);
const slugInAddress = () => { const s = new URLSearchParams(location.search).get("project"); return s ? bySlug(s)?.slug ?? null : null; };

/** Milestones for the date slip, oldest first. */
const DATES: [when: string, what: string][] = [
  ["2023", "Starts Computer Science, specialising in AI, at KLE Technological University"],
  ["Jun 2025", "Software engineering intern at KnitSpace, building product search and recommendations"],
  ["2025", "17th in the world at the WiDS Datathon, among more than 1,000 teams"],
  ["2025", "Qualifies in the Smart India Hackathon with TouristGuardian"],
  ["2026", "Best Paper award at ComSIA, for reinforcement learning in dynamic pricing"],
  ["2026", "Lead organiser and technical lead of the Ignitrix Hackathon"],
  ["2026", "Selected for the Amazon ML Summer School"],
  ["Mid 2026", "Project intern at Havells"],
  ["Aug 2027", "Graduates"],
];

const HEIGHTS = [326, 306, 340, 314, 334, 298, 320, 344, 308, 330];
type Group = { label: string; books: Book[] };
/** Phones get four books to a shelf. */
const phoneShelves: Group[][] = shelves.flat().flatMap((g) => {
  const rows: Group[][] = [];
  for (let i = 0; i < g.books.length; i += 4) rows.push([{ label: g.label + (i ? ", continued" : ""), books: g.books.slice(i, i + 4) }]);
  return rows;
});
const heightOf = new Map(shelves.flat().flatMap((g) => g.books).map((b, i) => [b.slug, HEIGHTS[i % HEIGHTS.length]]));

function Spine({ book, phone, last, picked, onOpen, onPoint }: { book: Book; phone: boolean; last: boolean; picked: string[] | null; onOpen: (b: Book, el: HTMLElement) => void; onPoint: (b: Book | null) => void }) {
  const k = phone ? .78 : 1, height = Math.round(heightOf.get(book.slug)! * k), width = Math.round((60 + Math.min(1, book.words / 3000) * 40) * k * (phone ? .86 : 1));
  const state = !picked ? "" : picked.includes(book.slug) ? " picked" : " faded";
  return <button type="button" className={"spine" + (last ? " lean" : "") + state} data-slug={book.slug} style={{ width, height }} aria-label={`Open ${book.title}: ${book.short}`}
    onClick={(e) => onOpen(book, e.currentTarget)} onMouseEnter={() => onPoint(book)} onFocus={() => onPoint(book)} onMouseLeave={() => onPoint(null)} onBlur={() => onPoint(null)}
    dangerouslySetInnerHTML={{ __html: spineMarkup(book, height) }} />;
}

function Shelf({ groups, phone, before, after, ...rest }: { groups: Group[]; phone: boolean; before?: React.ReactNode; after?: React.ReactNode; picked: string[] | null; onOpen: (b: Book, el: HTMLElement) => void }) {
  const [pointed, setPointed] = useState<Book | null>(null);
  return <section className={"bay row" + (pointed ? " hov" : "")} aria-label={groups.map((g) => g.label).join(" and ")}>
    <div className="stand">
      {before && <div className="fill">{before}</div>}
      {groups.map((g) => <div className="group" key={g.label}>
        {g.books.map((b, i) => <Spine key={b.slug} book={b} phone={phone} last={i === g.books.length - 1 && g.books.length > 3} onPoint={setPointed} {...rest} />)}
        <h2 className="lb">{g.label}</h2>
      </div>)}
      {after && <div className="fill">{after}</div>}
    </div>
    <div className="plank"><span className="say" aria-hidden="true">{pointed?.short}</span></div>
  </section>;
}

function Shelves({ phone, ...rest }: { phone: boolean; picked: string[] | null; onOpen: (b: Book, el: HTMLElement) => void }) {
  if (!phone) return <>
    <Shelf groups={shelves[0]} phone={false} after={<><Window /><Tea /></>} {...rest} />
    <Shelf groups={shelves[1]} phone={false} before={<><Clock /><Plant /><Cat /></>} {...rest} />
  </>;
  // Shelves that aren't full get something to look at.
  const things = [<><Window /><Tea /></>, <Plant key="p" />, <Cat key="c" />, <Clock key="t" />];
  const short = phoneShelves.filter((r) => r[0].books.length < 4);
  return <>{phoneShelves.map((r) => <Shelf key={r[0].label} groups={r} phone after={r[0].books.length < 4 ? things[short.indexOf(r) % things.length] : undefined} {...rest} />)}</>;
}

/** Skills as a card catalogue. Picking one pulls out the books that use it. */
const skillBooks = new Map(skillGroups.flatMap((g) => g.skills).map((s) => [s, booksUsing(s)]));
function Catalogue({ skill, onPick }: { skill: string | null; onPick: (s: string) => void }) {
  return <section className="bay catalogue" id="skills" aria-labelledby="skills-title">
    <h2 id="skills-title">Card catalogue</h2>
    <div className="cabinet">{skillGroups.map((g) => <div className="drawer" key={g.title}>
      <div className="card"><h3>{g.title}</h3><ul>{g.skills.map((s) => <li key={s}>{skillBooks.get(s)!.length
        ? <button type="button" aria-pressed={skill === s} onClick={() => onPick(s)}>{s}</button> : <span>{s}</span>}</li>)}</ul></div>
      <i className="pull" aria-hidden="true" />
    </div>)}</div>
    <div className="plank"><span>Pick a skill to find the books that use it</span></div>
  </section>;
}

const CLOTHS = [["#5b3620", "#fbeed3"], ["#1d6148", "#f5b324"], ["#f5b324", "#1f1730"], ["#641f4b", "#fbeed3"], ["#e4452b", "#fbeed3"], ["#fbeed3", "#1d6148"], ["#1f1730", "#f5b324"]];
const BLANKS = [[46, 220], [58, 200], [40, 232], [66, 210], [50, 224], [44, 196], [60, 228]];
function ReadingShelf() {
  return <section className="bay reading" id="reading" aria-labelledby="reading-title">
    <h2 className="wall" id="reading-title">What I read</h2>
    <div className="stand">{readingList.length
      ? <ul className="favourites">{readingList.map((b, i) => { const [c, f] = CLOTHS[i % CLOTHS.length]; return <li key={b.title} style={{ background: c, color: f, height: 196 + (i * 17) % 40 }}><b>{b.title}</b><span>{b.author}</span></li>; })}</ul>
      : <div className="blanks" aria-hidden="true">{BLANKS.map(([w, h], i) => <i key={i} style={{ width: w, height: h }} />)}</div>}</div>
    <div className="plank"><span>{readingList.length ? "Favourites, in no particular order" : "This shelf is still being filled"}</span></div>
    <Pictures />
  </section>;
}

function LibraryCard() {
  const [copied, setCopied] = useState(false);
  async function copy() {
    try { await navigator.clipboard.writeText(profile.email); setCopied(true); setTimeout(() => setCopied(false), 2000); }
    catch { location.href = "mailto:" + profile.email; }
  }
  return <article className="lcard" id="contact">
    <h2>Library card</h2><p className="nm">{profile.name}</p>
    <dl>
      <div><dt>Email</dt><dd><a href={"mailto:" + profile.email}>{profile.email}</a> <button type="button" onClick={copy}>{copied ? "Copied" : "Copy"}</button></dd></div>
      <div><dt>LinkedIn</dt><dd><a href={profile.linkedin} target="_blank" rel="noreferrer">simran-kalkeri</a></dd></div>
      <div><dt>GitHub</dt><dd><a href={profile.github} target="_blank" rel="noreferrer">simran-kalkeri</a></dd></div>
    </dl>
    <span className="sr-only" role="status">{copied ? "Email address copied" : ""}</span>
  </article>;
}

export default function Portfolio() {
  const phone = usePhone(), night = useLamp();
  const [reading, setReading] = useState<Book | null>(null);
  const [asking, setAsking] = useState(false);
  const [skill, setSkill] = useState<string | null>(null);
  const room = useRef<HTMLDivElement>(null), desk = useRef<HTMLDivElement>(null), prev = useRef<HTMLButtonElement>(null), next = useRef<HTMLButtonElement>(null);
  const bell = useRef<HTMLButtonElement>(null), askBook = useRef<HTMLButtonElement>(null), reader = useRef<Reader | null>(null), askingNow = useRef(false);
  useEffect(() => { askingNow.current = asking; }, [asking]);

  useEffect(() => {
    const title = document.title;
    const r = createReader({ desk: desk.current!, room: room.current!, prev: prev.current!, next: next.current!, blocked: () => askingNow.current,
      onChange(book) {
        setReading(book); document.title = book ? `${book.title}, Simran Kalkeri` : title;
        if (book || slugInAddress() === null) return;
        // Closing the book leaves its address: step back if opening it added one.
        setAsking(false);
        if (history.state?.book) history.back(); else history.replaceState(null, "", location.pathname);
      } });
    reader.current = r;
    const fromAddress = () => {
      const slug = slugInAddress(), now = r.current();
      if (!slug) { if (now) { setAsking(false); void r.shut(); } return; }
      const el = room.current?.querySelector<HTMLElement>(`[data-slug="${slug}"]`), book = books.find((b) => b.slug === slug);
      if (now || !el || !book) return;
      el.scrollIntoView({ block: "center", behavior: "instant" }); void r.open(book, el, "scrap");
    };
    let alive = true;
    void document.fonts.ready.then(() => { if (alive) fromAddress(); });
    addEventListener("popstate", fromAddress);
    return () => { alive = false; removeEventListener("popstate", fromAddress); r.destroy(); };
  }, []);

  function openBook(book: Book, el: HTMLElement) {
    if (reader.current?.current()) return;
    history.pushState({ book: book.slug }, "", "?project=" + book.slug); void reader.current?.open(book, el, "scrap");
  }
  function pickSkill(s: string) {
    if (s === skill) { setSkill(null); return; }
    setSkill(s); document.getElementById("shelf")?.scrollIntoView();
  }
  function closeLibrarian() { setAsking(false); requestAnimationFrame(() => (reading ? askBook : bell).current?.focus()); }
  const picked = skill ? skillBooks.get(skill)! : null;

  return <>
    <a className="skip-link" href="#shelf">Skip to the projects</a>
    <div id="room" ref={room}>
      <nav aria-label="Main"><a href="#shelf">Projects</a><a href="#skills">Skills</a><a href="#reading">What I read</a><a href="#author">About</a><a href="#contact">Contact</a><button type="button" onClick={() => setAsking(true)}>Ask the librarian</button></nav>
      <header className="bay hero" id="top">
        <div className="stand">
          <div className="words"><p className="tag"><span className="lit">I read fiction.</span><span className="fn">I write functions();</span></p><h1>Simran Kalkeri</h1></div>
          <Lamp />
        </div>
        <div className="plank"><span>Pull a book out to open it</span><span className="r">{night ? "Click the lamp for daylight" : "Click the lamp for night reading"}</span></div>
      </header>

      <main>
        <div id="shelf"><Shelves phone={phone} picked={picked} onOpen={openBook} /></div>
        <Catalogue skill={skill} onPick={pickSkill} />
        <ReadingShelf />
        <div className="lower">
          <div>
            <article className="author" id="author"><h2>About the author</h2>
              <p>Simran Kalkeri is a computer science student at KLE Technological University, specialising in artificial intelligence and graduating in 2027.</p>
              <p>She builds complete systems end to end: data pipelines with tests and evaluation, AI agents with guardrails and human review, and hardware connected to real dashboards.</p>
              <p>She leads her college&rsquo;s Data Science Club on the technical side, where she runs workshops and mentors peers. Outside of building things, she is a keen reader with a particular love for literature.</p></article>
            <LibraryCard />
          </div>
          <article className="slip" aria-labelledby="dates-title"><h2 id="dates-title">Date slip</h2>
            <ol>{DATES.map(([when, what]) => <li key={what}><time>{when}</time><span>{what}</span></li>)}</ol></article>
        </div>
      </main>
      <footer>Simran Kalkeri, {new Date().getFullYear()}. The portrait is an illustration.</footer>
    </div>

    {picked && !reading && <p className="finder" role="status"><span>{picked.length === 1 ? "1 book uses" : picked.length + " books use"} {skill}</span><button type="button" onClick={() => setSkill(null)}>Show all</button></p>}
    {!reading && !asking && <button ref={bell} type="button" className="bell" aria-label="Ask the librarian" onClick={() => setAsking(true)} aria-haspopup="dialog"><span dangerouslySetInnerHTML={{ __html: BELL }} /><b aria-hidden="true">Ask<i> the librarian</i></b></button>}

    <div id="desk" ref={desk} role="dialog" aria-modal="true" aria-label="Open book" hidden>
      <div className="vol" />
      <div className="ctl">
        <button type="button" className="flip prev" ref={prev} aria-label="Previous page" onClick={() => reader.current?.turn(-1)}><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12H5m7-7-7 7 7 7" /></svg><span>Back</span></button>
        <button type="button" onClick={() => void reader.current?.shut()}>Put it back</button>
        {reading?.askable && <button type="button" ref={askBook} onClick={() => setAsking(true)}>Ask<span> about this book</span></button>}
        <button type="button" className="flip next" ref={next} aria-label="Next page" onClick={() => reader.current?.turn(1)}><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15m-7-7 7 7-7 7" /></svg><span>Next</span></button>
      </div>
    </div>
    <Librarian open={asking} book={reading} onClose={closeLibrarian} />
  </>;
}
