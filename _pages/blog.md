---
layout: page
permalink: /blog/
title: blog
seo_title: "Blog: Reliable ML, Uncertainty & ML Systems | Muhammad Anas Raza"
description: "Practical notes on reliable machine learning: uncertainty quantification, calibration, conformal prediction, ML testing, and fast inference."
nav: true
nav_order: 5.5
pagination:
  enabled: true
  collection: posts
  permalink: /page/:num/
  per_page: 10
  sort_field: date
  sort_reverse: true
  trail:
    before: 1
    after: 3
---

{% if page.pagination.enabled %}
{% assign postlist = paginator.posts %}
{% else %}
{% assign postlist = site.posts %}
{% endif %}

<div class="blog-list">
  {% for post in postlist %}
    {% assign read_time = post.content | number_of_words | divided_by: 180 | plus: 1 %}
    <a class="blog-card" href="{{ post.url | relative_url }}">
      <h3>{{ post.title }}</h3>
      <p>{{ post.description }}</p>
      <span class="blog-meta"><i class="fa-regular fa-calendar"></i> {{ post.date | date: '%B %-d, %Y' }} &nbsp;·&nbsp; {{ read_time }} min read</span>
    </a>
  {% else %}
    <p>New posts are coming soon.</p>
  {% endfor %}
</div>

{% if page.pagination.enabled %}
{% include pagination.liquid %}
{% endif %}

<p class="blog-feed"><i class="fa-solid fa-rss"></i> Follow new posts with the <a href="{{ '/feed.xml' | relative_url }}">RSS feed</a>.</p>

<style>
  .blog-list {
    display: grid;
    gap: 1rem;
  }
  .blog-card {
    display: block;
    padding: 1.3rem 1.5rem;
    border: 1px solid var(--global-divider-color);
    border-radius: 14px;
    background: var(--global-card-bg-color);
    text-decoration: none !important;
    transition:
      border-color 0.2s ease,
      transform 0.2s ease,
      box-shadow 0.2s ease;
  }
  .blog-card:hover {
    border-color: var(--global-theme-color);
    transform: translateY(-2px);
    box-shadow: var(--shadow-md);
  }
  .blog-card h3 {
    font-family: var(--font-serif, inherit);
    font-size: 1.35rem;
    color: var(--global-text-color);
    margin: 0 0 0.4rem;
  }
  .blog-card p {
    color: var(--global-text-color-light);
    margin: 0 0 0.6rem;
  }
  .blog-meta,
  .blog-feed {
    font-size: 0.85rem;
    color: var(--global-text-color-light);
  }
  .blog-feed {
    margin-top: 1.5rem;
  }
</style>
