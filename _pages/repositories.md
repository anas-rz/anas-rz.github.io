---
layout: page
permalink: /repositories/
title: repositories
seo_title: "Open-Source Repositories | Muhammad Anas Raza"
description: "Open-source libraries you can install today: media forensics, attention in Rust, graph neural networks, vision models, and scientific ML on TensorFlow, PyTorch, and JAX."
nav: true
nav_order: 4
---

{% assign gh_user = site.data.repositories.github_users | first %}

<a class="gh-profile" href="https://github.com/{{ gh_user }}" target="_blank" rel="noopener noreferrer">
  <img src="https://github.com/{{ gh_user }}.png?size=120" alt="{{ gh_user }} on GitHub" width="56" height="56" loading="lazy">
  <span class="gh-profile-text">
    <span class="gh-profile-name">@{{ gh_user }}</span>
    <span class="gh-profile-sub">All repositories, contributions, and pull requests on GitHub</span>
  </span>
  <span class="gh-profile-cta"><i class="fa-brands fa-github"></i> View profile →</span>
</a>

<div class="repo-grid">
  {% for item in site.data.repositories.github_repos %}
    {% assign name = item.repo | split: '/' | last %}
    <article class="repo-card" data-repo="{{ item.repo }}">
      <a class="repo-card-link" href="https://github.com/{{ item.repo }}" target="_blank" rel="noopener noreferrer" aria-label="{{ name }} on GitHub"></a>
      <div class="repo-card-head">
        <i class="fa-regular fa-folder-open"></i>
        <span class="repo-name">{{ name }}</span>
      </div>
      <p class="repo-desc">{{ item.description }}</p>
      <div class="repo-meta">
        <span class="repo-lang"><span class="lang-dot lang-{{ item.language | downcase }}"></span>{{ item.language }}</span>
        <span class="repo-stat" data-stat="stars" hidden><i class="fa-regular fa-star"></i> <span></span></span>
        <span class="repo-stat" data-stat="forks" hidden><i class="fa-solid fa-code-fork"></i> <span></span></span>
        {% if item.docs %}
          <a class="repo-docs" href="{{ item.docs }}" target="_blank" rel="noopener noreferrer">Docs →</a>
        {% endif %}
      </div>
    </article>
  {% endfor %}
</div>

<script>
  // Fill in live star and fork counts; cards stay complete if the API is unavailable.
  document.querySelectorAll(".repo-card[data-repo]").forEach(function (card) {
    fetch("https://api.github.com/repos/" + card.dataset.repo)
      .then(function (r) {
        return r.ok ? r.json() : null;
      })
      .then(function (d) {
        if (!d) return;
        [
          ["stars", d.stargazers_count],
          ["forks", d.forks_count],
        ].forEach(function (pair) {
          if (!pair[1]) return;
          var el = card.querySelector('[data-stat="' + pair[0] + '"]');
          el.querySelector("span").textContent = pair[1];
          el.hidden = false;
        });
      })
      .catch(function () {});
  });
</script>

<style>
  .gh-profile {
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 14px 18px;
    margin: 0.5rem 0 1.6rem;
    border: 1px solid var(--global-divider-color);
    border-radius: 16px;
    background: var(--global-card-bg-color);
    box-shadow: var(--shadow-sm);
    color: var(--global-text-color) !important;
    text-decoration: none !important;
    transition: box-shadow 0.25s ease, border-color 0.25s ease;
  }
  .gh-profile:hover { box-shadow: var(--shadow-md); border-color: var(--global-theme-color); }
  .gh-profile img { border-radius: 50%; flex-shrink: 0; }
  .gh-profile-text { display: flex; flex-direction: column; min-width: 0; }
  .gh-profile-name { font-weight: 650; font-size: 1.02rem; }
  .gh-profile-sub { font-size: 0.85rem; color: var(--global-text-color-light); }
  .gh-profile-cta { margin-left: auto; font-size: 0.85rem; font-weight: 600; color: var(--global-theme-color); white-space: nowrap; }

  .repo-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 16px; margin-bottom: 2rem; }
  .repo-card {
    position: relative;
    display: flex;
    flex-direction: column;
    padding: 1.15rem 1.2rem 1rem;
    border: 1px solid var(--global-divider-color);
    border-radius: 16px;
    background: var(--global-card-bg-color);
    box-shadow: var(--shadow-sm);
    transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
  }
  .repo-card:hover {
    transform: translateY(-3px);
    box-shadow: var(--shadow-md);
    border-color: color-mix(in srgb, var(--global-theme-color) 35%, var(--global-divider-color));
  }
  .repo-card-link { position: absolute; inset: 0; border-radius: 16px; z-index: 1; }
  .repo-card-head { display: flex; align-items: center; gap: 8px; margin-bottom: 0.45rem; }
  .repo-card-head i { color: var(--global-theme-color); }
  .repo-name { font-weight: 650; font-size: 1rem; letter-spacing: -0.01em; color: var(--global-text-color); }
  .repo-desc { font-size: 0.87rem; line-height: 1.55; color: var(--global-text-color-light) !important; margin-bottom: 0.9rem; flex-grow: 1; }
  .repo-meta { display: flex; align-items: center; flex-wrap: wrap; gap: 14px; font-size: 0.8rem; color: var(--global-text-color-light); }
  .repo-meta span { color: var(--global-text-color-light); }
  .repo-lang { display: inline-flex; align-items: center; gap: 6px; }
  .lang-dot { width: 10px; height: 10px; border-radius: 50%; display: inline-block; background: #8b8b96; }
  .lang-python { background: #3572a5; }
  .lang-rust { background: #dea584; }
  .lang-c\+\+ { background: #f34b7d; }
  .repo-docs { position: relative; z-index: 2; margin-left: auto; font-weight: 600; color: var(--global-theme-color) !important; text-decoration: none !important; }
</style>
