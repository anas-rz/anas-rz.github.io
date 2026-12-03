---
layout: page
permalink: /publications/
title: publications
seo_title: "Publications | Muhammad Anas Raza"
description: "12 papers (7 first-author) with 250+ citations, including a Best Poster Award at IEEE IJCB 2024 and Q1 journals. Newest first."
nav: true
nav_order: 2
---

<!-- _pages/publications.md -->

<div class="pub-stats">
  <span><i class="fa-solid fa-file-lines"></i><strong>12</strong> papers</span>
  <span><i class="fa-solid fa-pen-nib"></i><strong>7</strong> first-author</span>
  <span><i class="fa-solid fa-quote-right"></i><strong>252</strong> citations</span>
  <span><i class="fa-solid fa-chart-line"></i>h-index <strong>6</strong></span>
  <span class="pub-stat-award"><i class="fa-solid fa-trophy"></i>Best Poster, IEEE IJCB 2024</span>
  <a class="pub-scholar" href="https://scholar.google.com/citations?user={{ site.data.socials.scholar_userid }}" target="_blank" rel="noopener noreferrer"
    ><i class="ai ai-google-scholar"></i> Google Scholar →</a
  >
</div>

<!-- Bibsearch Feature -->

{% include bib_search.liquid %}

<div class="publications">

{% bibliography %}

</div>

<style>
  .pub-stats { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin: 0.4rem 0 1.4rem; }
  .pub-stats span,
  .pub-scholar {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 6px 13px;
    font-size: 0.85rem;
    border-radius: 999px;
    border: 1px solid var(--global-divider-color);
    background: var(--global-card-bg-color);
    box-shadow: var(--shadow-sm);
  }
  .pub-stats i { color: var(--global-theme-color); font-size: 0.82rem; }
  .pub-stats strong { font-weight: 650; }
  .pub-stats .pub-stat-award i { color: #d97706; }
  .pub-scholar { margin-left: auto; font-weight: 600; color: var(--global-theme-color) !important; text-decoration: none !important; }
  .pub-scholar:hover { border-color: var(--global-theme-color); }
</style>
