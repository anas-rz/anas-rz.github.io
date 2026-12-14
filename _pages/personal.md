---
layout: page
permalink: /personal/
title: personal
seo_title: "Personal: Reading, Boxing & Fitness | Muhammad Anas Raza"
description: "Away from the keyboard: Muhammad Anas Raza on reading self-help, humour and history, always learning, boxing with Dragon Gate Martial Arts at Oakland University, and training for 20 pull-ups."
nav: true
nav_order: 6
# Pull-up log: add a new line for each test set (newest last).
pullups:
  goal: 20
  log:
    - date: 2026-12-07
      reps: 16
    - date: 2026-12-12
      reps: 18
---

<div class="personal-list">
  <div class="personal-item">
    <i class="fa-solid fa-book-open"></i>
    <div>
      <h3>Reading</h3>
      <p>I love reading books, most often self-help, and I dabble in humour, satire, history and fiction. A good book changes how I spend my days.</p>
      <div class="now-reading">
        <span class="now-label"><span class="now-dot"></span>Currently reading</span>
        <p class="now-title"><em>How to Be Good at Life</em> by Ben Meer</p>
        <p class="now-note">A great take on why we should have systems for everything.</p>
      </div>
      <dl class="book-shelf">
        <div>
          <dt><i class="fa-solid fa-heart"></i> All-time favourites</dt>
          <dd>
            <ul class="read-list">
              <li><em>Aab-e-Gum</em> by Mushtaq Ahmad Yusufi</li>
              <li><em>Khumaar-e-Gandum</em> by Ibn-e-Insha</li>
            </ul>
          </dd>
        </div>
      </dl>
      <details class="shelf-more">
        <summary>
          <span><i class="fa-solid fa-check"></i> Previously read</span>
          <span class="shelf-count">9 books <i class="fa-solid fa-chevron-down"></i></span>
        </summary>
        <ul class="read-list">
            <li><em>Supercommunicators</em> by Charles Duhigg</li>
            <li><em>Shauq-e-Awargi</em> by Ata-ul-Haq Qasmi</li>
            <li><em>The Compound Effect</em> by Darren Hardy</li>
            <li><em>Influence</em> by Robert Cialdini</li>
            <li><em>Discipline Is Destiny</em> by Ryan Holiday</li>
            <li><em>Ego Is the Enemy</em> by Ryan Holiday</li>
            <li><em>Win Every Argument</em> by Mehdi Hasan</li>
            <li><em>The Power of Habit</em> by Charles Duhigg</li>
            <li><em>Three Men in a Boat</em> by Jerome K. Jerome</li>
        </ul>
      </details>
      <div class="reading-roots">
        <span class="roots-label"><i class="fa-solid fa-clock-rotate-left"></i> Where it started</span>
        <p>
          The first book I ever read was <em>Muhammad Bin Qasim</em> by Naseem Hijazi. As a kid I read the monthly children's magazines
          <em>Hamdard Naunehal</em> and <em>Phool</em>, and as a teenager I moved on to spy novels by Tariq Ismail Sagar and historical
          novels by Naseem Hijazi.
        </p>
      </div>
    </div>
  </div>
  <div class="personal-item">
    <i class="fa-solid fa-seedling"></i>
    <div>
      <h3>Always learning</h3>
      <p>I keep learning new things, inside computer science and well outside it.</p>
    </div>
  </div>
  <div class="personal-item">
    <i class="fa-solid fa-person-running"></i>
    <div>
      <h3>Staying active</h3>
      <p>I love physical activity. My current goal: <strong>20 pull-ups in one set</strong>. I'm working my way there.</p>
      {% assign pu_log = page.pullups.log | sort: "date" %}
      {% assign pu_goal = page.pullups.goal %}
      {% assign pu_last = pu_log | last %}
      {% assign pu_pct = pu_last.reps | times: 100 | divided_by: pu_goal %}
      {% if pu_pct > 100 %}{% assign pu_pct = 100 %}{% endif %}
      {% assign pu_left = pu_goal | minus: pu_last.reps %}
      <div class="pullup-tracker" aria-label="Pull-up progress: {{ pu_last.reps }} of {{ pu_goal }}">
        <div class="pu-head">
          <span class="pu-count"><strong>{{ pu_last.reps }}</strong> / {{ pu_goal }}</span>
          <span class="pu-left">
            {% if pu_left > 0 %}{{ pu_left }} to go{% else %}Goal reached 🎉{% endif %}
          </span>
        </div>
        <div class="pu-bar"><span style="--pu-pct: {{ pu_pct }}%"></span></div>
        <ol class="pu-log">
          {% assign pu_prev = nil %}
          {% for e in pu_log %}
            {% assign h = e.reps | times: 100 | divided_by: pu_goal %}
            <li class="{% if forloop.last %}is-latest{% endif %}">
              <span class="pu-col"><span style="--pu-h: {{ h }}%"></span></span>
              <span class="pu-reps">
                {{- e.reps -}}
                {%- if pu_prev -%}
                  {%- assign d = e.reps | minus: pu_prev -%}
                  {%- if d > 0 %} <em>+{{ d }}</em>{% endif -%}
                {%- endif -%}
              </span>
              <time datetime="{{ e.date | date: '%Y-%m-%d' }}">{{ e.date | date: '%b %-d' }}</time>
            </li>
            {% assign pu_prev = e.reps %}
          {% endfor %}
        </ol>
      </div>
    </div>
  </div>
  <div class="personal-item">
    <i class="fa-solid fa-hand-fist"></i>
    <div>
      <h3>Boxing</h3>
      <p>I box sometimes, and I'm part of the <strong>Dragon Gate Martial Arts</strong> club at Oakland University.</p>
    </div>
  </div>
</div>

<style>
  .personal-list {
    display: grid;
    gap: 1rem;
    max-width: 640px;
  }
  .personal-item {
    display: flex;
    gap: 1.1rem;
    align-items: flex-start;
    padding: 1.25rem 1.4rem;
    border: 1px solid var(--global-divider-color);
    border-radius: 14px;
    background: var(--global-card-bg-color);
  }
  .personal-item > i {
    font-size: 1.3rem;
    color: var(--global-theme-color);
    margin-top: 0.3rem;
    flex: 0 0 1.6rem;
    width: 1.6rem;
    text-align: center;
  }
  .personal-item h3 {
    font-family: var(--font-serif, inherit);
    font-size: 1.25rem;
    margin: 0 0 0.25rem;
  }
  .personal-item p {
    margin: 0;
    color: var(--global-text-color-light);
  }
  .now-reading {
    margin-top: 0.9rem;
    padding: 0.75rem 0.95rem;
    border-left: 3px solid var(--global-theme-color);
    border-radius: 0 10px 10px 0;
    background: color-mix(in srgb, var(--global-theme-color) 8%, transparent);
  }
  .now-label {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--global-theme-color);
  }
  .now-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--global-theme-color);
    animation: now-pulse 1.8s ease-in-out infinite;
  }
  .personal-item p.now-title {
    margin-top: 0.25rem;
    color: var(--global-text-color);
    font-weight: 500;
  }
  .personal-item p.now-note {
    font-size: 0.9rem;
  }
  .book-shelf {
    display: grid;
    gap: 0.6rem;
    margin: 0.7rem 0 0;
  }
  .book-shelf > div {
    padding: 0.6rem 0.85rem;
    border: 1px solid var(--global-divider-color);
    border-radius: 10px;
  }
  .book-shelf dt {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--global-text-color-light);
  }
  .book-shelf dt i {
    color: var(--global-theme-color);
    margin-right: 0.2rem;
  }
  .book-shelf dd {
    margin: 0.2rem 0 0;
    font-size: 0.92rem;
    color: var(--global-text-color);
  }
  .read-list {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 0.25rem 1rem;
    margin: 0.15rem 0 0;
    padding: 0;
    list-style: none;
  }
  .read-list li {
    position: relative;
    padding-left: 0.9rem;
  }
  .read-list li::before {
    content: "";
    position: absolute;
    left: 0;
    top: 0.6em;
    width: 5px;
    height: 5px;
    border-radius: 50%;
    background: var(--global-theme-color);
  }
  .shelf-more {
    margin-top: 0.6rem;
    padding: 0.6rem 0.85rem;
    border: 1px solid var(--global-divider-color);
    border-radius: 10px;
  }
  .shelf-more summary {
    display: flex;
    justify-content: space-between;
    align-items: center;
    cursor: pointer;
    list-style: none;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--global-text-color-light);
  }
  .shelf-more summary::-webkit-details-marker {
    display: none;
  }
  .shelf-more summary i.fa-check {
    color: var(--global-theme-color);
    margin-right: 0.2rem;
  }
  .shelf-count {
    letter-spacing: 0.02em;
    text-transform: none;
    font-weight: 500;
  }
  .shelf-count i {
    margin-left: 0.3rem;
    transition: transform 0.2s ease;
  }
  .shelf-more[open] .shelf-count i {
    transform: rotate(180deg);
  }
  .shelf-more summary:hover,
  .shelf-more summary:focus-visible {
    color: var(--global-theme-color);
  }
  .shelf-more .read-list {
    margin-top: 0.5rem;
    font-size: 0.92rem;
    color: var(--global-text-color);
  }
  .reading-roots {
    margin-top: 0.9rem;
    padding-top: 0.8rem;
    border-top: 1px dashed var(--global-divider-color);
  }
  .roots-label {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--global-text-color-light);
  }
  .roots-label i {
    color: var(--global-theme-color);
    margin-right: 0.2rem;
  }
  .personal-item .reading-roots p {
    margin-top: 0.3rem;
    font-size: 0.92rem;
  }
  @keyframes now-pulse {
    50% {
      opacity: 0.3;
    }
  }
  .personal-item > div {
    flex: 1;
    min-width: 0;
  }
  .pullup-tracker {
    margin-top: 1rem;
  }
  .pu-head {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 0.4rem;
  }
  .pu-count {
    font-size: 0.95rem;
    color: var(--global-text-color-light);
  }
  .pu-count strong {
    font-size: 1.6rem;
    color: var(--global-theme-color);
  }
  .pu-left {
    font-size: 0.85rem;
    color: var(--global-text-color-light);
  }
  .pu-bar {
    height: 10px;
    border-radius: 999px;
    background: var(--global-divider-color);
    overflow: hidden;
  }
  .pu-bar > span {
    display: block;
    height: 100%;
    width: var(--pu-pct);
    border-radius: inherit;
    background: var(--global-theme-color);
    animation: pu-fill 1.2s ease-out;
  }
  .pu-log {
    list-style: none;
    display: flex;
    gap: 1.2rem;
    margin: 1rem 0 0;
    padding: 0;
  }
  .pu-log li {
    display: flex;
    flex-direction: column;
    align-items: center;
    font-size: 0.8rem;
    color: var(--global-text-color-light);
  }
  .pu-col {
    position: relative;
    width: 1.4rem;
    height: 4.5rem;
    border-radius: 6px;
    background: var(--global-divider-color);
    overflow: hidden;
  }
  .pu-col > span {
    position: absolute;
    bottom: 0;
    left: 0;
    right: 0;
    height: var(--pu-h);
    background: var(--global-theme-color);
    opacity: 0.45;
    animation: pu-grow 1s ease-out;
  }
  .pu-log li.is-latest .pu-col > span {
    opacity: 1;
  }
  .pu-reps {
    margin-top: 0.3rem;
    font-weight: 600;
    color: var(--global-text-color);
  }
  .pu-reps em {
    font-style: normal;
    font-weight: 500;
    color: var(--global-theme-color);
  }
  @keyframes pu-fill {
    from { width: 0; }
  }
  @keyframes pu-grow {
    from { height: 0; }
  }
  @media (prefers-reduced-motion: reduce) {
    .pu-bar > span,
    .pu-col > span,
    .now-dot {
      animation: none;
    }
  }
</style>
