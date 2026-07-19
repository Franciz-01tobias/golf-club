#!/usr/bin/env python3
"""Generate aptitude test HTML from markdown sources."""

import re
import html
from pathlib import Path
from collections import OrderedDict

ROOT = Path(__file__).resolve().parent
CAND = (ROOT / "TCB-ICT-Officer-Datacenter-Aptitude-Test-CANDIDATE.md").read_text()
KEY = (ROOT / "TCB-ICT-Officer-Datacenter-Aptitude-Test.md").read_text()


def parse_candidate(text: str):
    parts_order = []
    questions = OrderedDict()
    current_part = ""
    current_q = None

    for line in text.splitlines():
        m = re.match(r"^## (.+)$", line)
        if m:
            current_part = m.group(1).strip()
            if current_part not in parts_order:
                parts_order.append(current_part)
            continue

        mq = re.match(r"^\*\*Q(\d+)\.\*\*\s*(.+)$", line)
        if mq:
            qnum = int(mq.group(1))
            current_q = {
                "num": qnum,
                "text": mq.group(2).strip(),
                "options": [],
                "part": current_part,
            }
            questions[qnum] = current_q
            continue

        mo = re.match(r"^([A-D])\)\s*(.+)$", line)
        if mo and current_q is not None and len(current_q["options"]) < 4:
            current_q["options"].append((mo.group(1), mo.group(2).strip()))

    return parts_order, questions


def parse_answers(text: str):
    answers = {}
    # Split on horizontal rules between questions
    chunks = re.split(r"\n---\n", text)
    for chunk in chunks:
        mq = re.search(r"\*\*Q(\d+)\.\*\*", chunk)
        ma = re.search(r"\*\*Answer:\*\*\s*([A-D])", chunk)
        me = re.search(r"\*\*Explanation:\*\*\s*(.+)", chunk)
        if mq and ma:
            answers[int(mq.group(1))] = {
                "answer": ma.group(1),
                "explanation": me.group(1).strip() if me else "",
            }
    return answers


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def render_question(q, ans, show_answers_default=False):
    num = q["num"]
    opts_html = []
    correct = ans["answer"] if ans else ""
    for letter, text in q["options"]:
        is_correct = letter == correct
        cls = "option"
        badge = ""
        if is_correct:
            cls += " correct"
            badge = '<span class="badge answer-only">Correct</span>'
        opts_html.append(
            f'<label class="{cls}"><span class="letter">{letter}</span>'
            f"<span>{esc(text)}</span>{badge}</label>"
        )

    answer_block = ""
    if ans:
        answer_block = f"""
        <div class="answer-panel answer-only">
          <div class="answer-line"><strong>Answer:</strong> {esc(ans['answer'])}</div>
          <div class="explain"><strong>Explanation:</strong> {esc(ans['explanation'])}</div>
        </div>"""

    return f"""
    <article class="question" id="q{num}" data-answer="{esc(correct)}">
      <h3><span class="qnum">Q{num}.</span> {esc(q['text'])}</h3>
      <div class="options">
        {''.join(opts_html)}
      </div>
      {answer_block}
    </article>
    """


def build_html(parts_order, questions, answers) -> str:
    body_parts = []
    for part in parts_order:
        qs = [q for q in questions.values() if q["part"] == part]
        if not qs:
            continue
        items = "\n".join(render_question(q, answers.get(q["num"])) for q in qs)
        body_parts.append(
            f'<section class="part"><h2>{esc(part)}</h2>\n{items}\n</section>'
        )

    # Answer key table
    rows = []
    for i in range(1, 101):
        a = answers.get(i, {}).get("answer", "—")
        rows.append(f"<td><b>{i}</b> {a}</td>")
    key_rows = []
    for i in range(0, 100, 5):
        key_rows.append("<tr>" + "".join(rows[i : i + 5]) + "</tr>")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>TCB ICT Officer — Datacentre &amp; Server Admin Aptitude Test (VM Focus)</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Serif:wght@500;600;700&display=swap" rel="stylesheet" />
<style>
  :root {{
    --ink: #12202c;
    --muted: #516270;
    --line: #d2dbe3;
    --paper: #eef3f6;
    --card: #ffffff;
    --brand: #0b3d2e;
    --brand-2: #1f6f54;
    --accent: #0e6e8c;
    --correct: #e8f5ef;
    --correct-border: #1f6f54;
    --shadow: 0 10px 30px rgba(18, 32, 44, 0.08);
  }}

  * {{ box-sizing: border-box; }}
  html {{ scroll-behavior: smooth; }}
  body {{
    margin: 0;
    font-family: "IBM Plex Sans", sans-serif;
    color: var(--ink);
    background:
      radial-gradient(1100px 480px at 8% -12%, rgba(14,110,140,.14), transparent 55%),
      radial-gradient(900px 420px at 100% 0%, rgba(31,111,84,.12), transparent 50%),
      linear-gradient(180deg, #e7eef3 0%, var(--paper) 40%, #e9f1ec 100%);
    line-height: 1.55;
  }}

  .wrap {{
    width: min(920px, calc(100% - 2rem));
    margin: 0 auto;
    padding: 1.5rem 0 4rem;
  }}

  .toolbar {{
    position: sticky;
    top: 0;
    z-index: 20;
    display: flex;
    flex-wrap: wrap;
    gap: .6rem;
    align-items: center;
    justify-content: space-between;
    padding: .75rem 1rem;
    margin: 0 0 1.25rem;
    background: rgba(255,255,255,.88);
    backdrop-filter: blur(10px);
    border: 1px solid var(--line);
    border-radius: 14px;
    box-shadow: var(--shadow);
  }}
  .toolbar .left {{ display: flex; gap: .5rem; flex-wrap: wrap; align-items: center; }}
  .toolbar button, .toolbar a.btn {{
    appearance: none;
    border: 1px solid var(--line);
    background: #fff;
    color: var(--ink);
    font: inherit;
    font-weight: 600;
    font-size: .9rem;
    padding: .55rem .9rem;
    border-radius: 10px;
    cursor: pointer;
    text-decoration: none;
  }}
  .toolbar button.primary {{
    background: var(--brand);
    border-color: var(--brand);
    color: #fff;
  }}
  .toolbar button:hover, .toolbar a.btn:hover {{ border-color: var(--brand-2); }}
  .mode-pill {{
    font-size: .82rem;
    font-weight: 600;
    color: var(--brand);
    background: #e7f2ec;
    padding: .35rem .7rem;
    border-radius: 999px;
  }}

  .hero {{
    background: linear-gradient(145deg, var(--brand) 0%, #0f4f3b 55%, #163a48 100%);
    color: #f4faf7;
    border-radius: 20px;
    padding: 2rem 1.75rem;
    margin-bottom: 1.25rem;
    box-shadow: var(--shadow);
    position: relative;
    overflow: hidden;
  }}
  .hero::after {{
    content: "";
    position: absolute;
    inset: auto -20% -40% 40%;
    height: 220px;
    background: radial-gradient(circle, rgba(255,255,255,.12), transparent 65%);
  }}
  .hero .eyebrow {{
    letter-spacing: .12em;
    text-transform: uppercase;
    font-size: .72rem;
    font-weight: 700;
    opacity: .8;
    margin: 0 0 .6rem;
  }}
  .hero h1 {{
    font-family: "IBM Plex Serif", serif;
    font-size: clamp(1.55rem, 3vw, 2.15rem);
    line-height: 1.2;
    margin: 0 0 .75rem;
    max-width: 18ch;
    position: relative;
    z-index: 1;
  }}
  .hero p {{
    margin: 0;
    max-width: 52ch;
    color: rgba(244,250,247,.9);
    position: relative;
    z-index: 1;
  }}
  .meta {{
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: .75rem;
    margin-top: 1.25rem;
    position: relative;
    z-index: 1;
  }}
  .meta div {{
    background: rgba(255,255,255,.08);
    border: 1px solid rgba(255,255,255,.14);
    border-radius: 12px;
    padding: .7rem .8rem;
  }}
  .meta span {{ display: block; font-size: .72rem; opacity: .75; }}
  .meta strong {{ font-size: .95rem; }}

  .card {{
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 1.25rem 1.35rem;
    margin-bottom: 1rem;
    box-shadow: var(--shadow);
  }}
  .card h2, .part > h2 {{
    font-family: "IBM Plex Serif", serif;
    font-size: 1.25rem;
    margin: 0 0 .75rem;
    color: var(--brand);
  }}
  .instructions ol {{ margin: .4rem 0 0 1.1rem; padding: 0; }}
  .instructions li {{ margin: .25rem 0; }}

  .fields {{
    display: grid;
    grid-template-columns: 2fr 1fr 1fr;
    gap: .75rem;
    margin-top: 1rem;
  }}
  .field label {{
    display: block;
    font-size: .78rem;
    font-weight: 600;
    color: var(--muted);
    margin-bottom: .25rem;
  }}
  .field .line {{
    border: none;
    border-bottom: 1.5px solid var(--line);
    min-height: 1.8rem;
  }}

  .part {{ margin: 1.5rem 0 2rem; }}
  .part > h2 {{
    position: sticky;
    top: 4.2rem;
    background: rgba(238,243,246,.94);
    backdrop-filter: blur(8px);
    padding: .55rem 0;
    z-index: 10;
    border-bottom: 2px solid rgba(11,61,46,.18);
  }}

  .question {{
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 1rem 1.1rem 1.05rem;
    margin: .85rem 0;
  }}
  .question h3 {{
    margin: 0 0 .7rem;
    font-size: 1.02rem;
    font-weight: 600;
  }}
  .qnum {{ color: var(--accent); margin-right: .25rem; }}

  .options {{ display: grid; gap: .4rem; }}
  .option {{
    display: grid;
    grid-template-columns: auto 1fr auto;
    gap: .65rem;
    align-items: start;
    padding: .55rem .7rem;
    border: 1px solid var(--line);
    border-radius: 10px;
    background: #fbfcfd;
  }}
  .letter {{
    width: 1.5rem;
    height: 1.5rem;
    border-radius: 999px;
    display: inline-grid;
    place-items: center;
    font-size: .78rem;
    font-weight: 700;
    background: #e8eef2;
    color: var(--ink);
  }}
  body.show-answers .option.correct {{
    background: var(--correct);
    border-color: var(--correct-border);
  }}
  .badge {{
    font-size: .68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: .04em;
    color: var(--brand);
    background: #d9eee4;
    padding: .2rem .45rem;
    border-radius: 999px;
    align-self: center;
  }}

  .answer-panel {{
    margin-top: .75rem;
    padding: .75rem .85rem;
    border-left: 4px solid var(--brand-2);
    background: #f3faf6;
    border-radius: 0 10px 10px 0;
    font-size: .94rem;
  }}
  .answer-line {{ margin-bottom: .35rem; }}
  .explain {{ color: var(--muted); }}

  /* Candidate mode hides answers */
  body:not(.show-answers) .answer-only {{ display: none !important; }}

  .key-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: .92rem;
  }}
  .key-table td {{
    border: 1px solid var(--line);
    padding: .45rem .55rem;
    width: 20%;
  }}

  .footer-note {{
    margin-top: 2rem;
    color: var(--muted);
    font-size: .88rem;
    text-align: center;
  }}

  @media (max-width: 720px) {{
    .meta {{ grid-template-columns: 1fr 1fr; }}
    .fields {{ grid-template-columns: 1fr; }}
    .part > h2 {{ top: 5.6rem; }}
  }}

  @media print {{
    body {{ background: #fff; }}
    .toolbar {{ display: none !important; }}
    .hero, .card, .question, .part > h2 {{
      box-shadow: none !important;
      break-inside: avoid;
    }}
    .part > h2 {{ position: static; background: none; }}
    .wrap {{ width: 100%; padding: 0; }}
    a {{ color: inherit; text-decoration: none; }}
  }}
</style>
</head>
<body>
  <div class="wrap">
    <div class="toolbar">
      <div class="left">
        <button type="button" class="primary" id="toggleAnswers">Show answers</button>
        <button type="button" id="printBtn">Print</button>
        <a class="btn" href="#answer-key">Answer key</a>
      </div>
      <span class="mode-pill" id="modePill">Candidate mode</span>
    </div>

    <header class="hero">
      <p class="eyebrow">Tanzania Commercial Bank</p>
      <h1>ICT Officer Aptitude Test</h1>
      <p>Datacentre &amp; Server Administrator — VM / VMware focused assessment aligned to the May 2026 recruitment advert.</p>
      <div class="meta">
        <div><span>Questions</span><strong>100</strong></div>
        <div><span>Duration</span><strong>120 minutes</strong></div>
        <div><span>Marks</span><strong>100 (1 each)</strong></div>
        <div><span>Pass mark</span><strong>70%</strong></div>
      </div>
    </header>

    <section class="card instructions">
      <h2>Instructions</h2>
      <ol>
        <li>Answer all questions.</li>
        <li>Choose <strong>one</strong> best answer for each question (A–D).</li>
        <li>Record answers clearly (question number + letter).</li>
        <li>No phones or external notes unless permitted by the invigilator.</li>
      </ol>
      <div class="fields">
        <div class="field"><label>Candidate name</label><div class="line"></div></div>
        <div class="field"><label>Date</label><div class="line"></div></div>
        <div class="field"><label>Score / 100</label><div class="line"></div></div>
      </div>
    </section>

    {''.join(body_parts)}

    <section class="card answer-only" id="answer-key">
      <h2>Quick answer key</h2>
      <table class="key-table">
        {''.join(key_rows)}
      </table>
    </section>

    <p class="footer-note">
      Prepared for Tanzania Commercial Bank ICT Officer I (Datacentre &amp; Server Administrator) recruitment assessment.
      Use Candidate mode for sitting the test; switch to Marker mode for answers and explanations.
    </p>
  </div>

<script>
  const body = document.body;
  const btn = document.getElementById('toggleAnswers');
  const pill = document.getElementById('modePill');
  const printBtn = document.getElementById('printBtn');

  function setMode(show) {{
    body.classList.toggle('show-answers', show);
    btn.textContent = show ? 'Hide answers' : 'Show answers';
    pill.textContent = show ? 'Marker mode' : 'Candidate mode';
  }}

  btn.addEventListener('click', () => setMode(!body.classList.contains('show-answers')));
  printBtn.addEventListener('click', () => window.print());

  // Optional: ?answers=1 opens in marker mode
  const params = new URLSearchParams(location.search);
  if (params.get('answers') === '1') setMode(true);
</script>
</body>
</html>
"""


def main():
    parts_order, questions = parse_candidate(CAND)
    answers = parse_answers(KEY)

    if len(questions) != 100:
        raise SystemExit(f"Expected 100 questions, got {len(questions)}")
    if len(answers) != 100:
        missing = [i for i in range(1, 101) if i not in answers]
        raise SystemExit(f"Expected 100 answers, got {len(answers)}; missing {missing[:20]}")

    out = ROOT / "TCB-ICT-Officer-Datacenter-Aptitude-Test.html"
    out.write_text(build_html(parts_order, questions, answers), encoding="utf-8")
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
