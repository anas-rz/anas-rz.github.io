---
layout: about
title: about
seo_title: "Muhammad Anas Raza | ML Systems & Research Engineer"
description: "Muhammad Anas Raza is an ML systems and research engineer and Ph.D. candidate at Oakland University working on reliable ML, uncertainty quantification, and fast inference."
permalink: /
subtitle: ML Systems &amp; Research Engineer · Ph.D. Candidate, Oakland University

profile:
  align: right
  image: prof_pic_future.jpg
  image_circular: false
  more_info: >
    <p class="mb-1 font-weight-bold" style="font-size: 0.95rem;">Rochester, MI</p>
    <p class="text-muted small mb-2">Oakland University</p>
    <div style="margin-top: 8px;">
      <span class="open-badge"><span class="pulse-dot"></span>Open to ML Systems &amp; Research Roles</span>
    </div>

selected_papers: true
social: true

announcements:
  enabled: false
latest_posts:
  enabled: false
---

<div class="bio-intro">
  <p class="hero-headline">
    I turn ML research into <em>fast, tested, production-ready</em> systems.
  </p>
  <p class="lead" style="font-size: 1.08rem; line-height: 1.8; font-weight: 400; margin-bottom: 1rem;">
    Getting a model from paper to product usually takes three people: a researcher to invent it, a systems engineer to make it fast, and a software engineer to ship it.
    My work spans all three.
  </p>
  <p style="font-size: 0.98rem; line-height: 1.75; font-weight: 400; color: var(--global-text-color);">
    I am a <strong>Ph.D. candidate in Computer Science &amp; Informatics at Oakland University</strong> with 5+ years of research and industry experience.
    I wrote <strong>timm.cpp</strong>, a C++ engine that loads 106 vision models <strong>up to 25.8× faster</strong> than PyTorch.
    I have <strong>20+ pull requests merged into Keras 3</strong>, and my papers have <strong>250+ citations</strong>, including an <strong>IEEE IJCB 2024 Best Poster Award</strong>.
    My focus is <a href="{{ '/reliable-ml/' | relative_url }}"><strong>reliable machine learning</strong></a>: models that report calibrated uncertainty, pass numerical parity tests, and can be debugged automatically when they fail.
  </p>
  <div class="cta-row">
    <a class="cta-btn cta-primary" href="mailto:{{ site.data.socials.email }}?subject=Role%20inquiry%20from%20your%20portfolio"><i class="fa-solid fa-envelope mr-1"></i> Start a conversation</a>
    <a class="cta-btn" href="{{ site.data.socials.cv_pdf | relative_url }}" target="_blank" rel="noopener noreferrer"><i class="fa-solid fa-file-arrow-down mr-1"></i> Résumé (PDF)</a>
    <a class="cta-btn" href="{{ '/projects/' | relative_url }}"><i class="fa-solid fa-diagram-project mr-1"></i> View projects</a>
  </div>
  <p class="availability-note">
    <i class="fa-solid fa-briefcase mr-1"></i>
    I am talking with teams about ML Systems, Research Engineer, and postdoctoral roles.
  </p>
</div>

<div style="clear: both; margin-top: 1.5rem;"></div>

<!-- Authority: where the work has been peer-reviewed and merged -->
<div class="authority-strip">
  <div class="authority-label">Peer-reviewed and merged at</div>
  <div class="authority-items">
    <span>CVPR Workshops</span>
    <span>Information Sciences <em>(Q1)</em></span>
    <span>Empirical Software Engineering <em>(Q1)</em></span>
    <span>EASE <em>(CORE A)</em></span>
    <span>IEEE BigData</span>
    <span>IEEE IJCB <em>(Best Poster)</em></span>
    <span>IEEE QRS</span>
    <span>Keras 3 core</span>
  </div>
</div>

<!-- Proof bar -->
<div id="highlights" class="row text-center g-2 justify-content-center" style="margin-top: 1.5rem; margin-bottom: 0.5rem;">
  <div class="col-6 col-md-4 mb-3">
    <div class="p-3 rounded metric-card">
      <div class="metric-value">25.8×</div>
      <div class="metric-label">Faster cold start than PyTorch</div>
    </div>
  </div>
  <div class="col-6 col-md-4 mb-3">
    <div class="p-3 rounded metric-card">
      <div class="metric-value">250+</div>
      <div class="metric-label">Citations · h-index 6</div>
    </div>
  </div>
  <div class="col-6 col-md-4 mb-3">
    <div class="p-3 rounded metric-card">
      <div class="metric-value">12</div>
      <div class="metric-label">Papers · 7 first-author</div>
    </div>
  </div>
  <div class="col-6 col-md-4 mb-3">
    <div class="p-3 rounded metric-card">
      <div class="metric-value">20+</div>
      <div class="metric-label">PRs merged into Keras 3</div>
    </div>
  </div>
  <div class="col-6 col-md-4 mb-3">
    <div class="p-3 rounded metric-card">
      <div class="metric-value">106</div>
      <div class="metric-label">Vision models ported to C++</div>
    </div>
  </div>
  <div class="col-6 col-md-4 mb-3">
    <div class="p-3 rounded metric-card">
      <div class="metric-value">137</div>
      <div class="metric-label">Citations on one CVPRW paper</div>
    </div>
  </div>
</div>

<hr class="section-rule">

<div class="d-flex justify-content-between align-items-baseline mb-2">
  <h3 id="what-you-get" style="font-weight: 700; margin-bottom: 0;">What you get when you hire me</h3>
  <a href="{{ '/projects/' | relative_url }}" class="small font-weight-bold section-link">All projects →</a>
</div>

<div class="row g-3 mb-2 mt-3">
  <div class="col-md-6 mb-3">
    <div class="p-3 rounded h-100 system-feature-card">
      <div class="d-flex justify-content-between align-items-center mb-2">
        <h5 class="font-weight-bold mb-0" style="font-size: 1.05rem;"><i class="fa-solid fa-gauge-high mr-2" style="color: var(--global-theme-color);"></i>Models that load fast and run lean</h5>
        <span class="project-tag">C++ · Rust</span>
      </div>
      <p class="small mb-2 problem-line"><strong>The problem:</strong> Python start-up time and model size make serverless and edge deployment slow and expensive.</p>
      <ul class="small text-muted proof-list">
        <li><strong>Up to 25.8× faster cold start</strong>: 95 ms vs. 2,453 ms on LeViT, with zero-copy <code>mmap</code></li>
        <li><strong>3.4× to 5.8× smaller weights</strong> with calibrated quantization and 98%+ agreement with F32</li>
        <li><strong>attention-rs:</strong> 38+ attention mechanisms in pure Rust, matching PyTorch on 124 of 124 parity tests, with causal linear attention <strong>13.9× faster</strong> than PyTorch on CPU</li>
      </ul>
      <div class="mt-auto pt-2"><a href="{{ '/projects/1_timm_cpp/' | relative_url }}" class="small font-weight-bold section-link">timm.cpp →</a> <a href="{{ '/projects/18_attention_rs/' | relative_url }}" class="small font-weight-bold section-link ml-3">attention-rs →</a></div>
    </div>
  </div>

  <div class="col-md-6 mb-3">
    <div class="p-3 rounded h-100 system-feature-card">
      <div class="d-flex justify-content-between align-items-center mb-2">
        <h5 class="font-weight-bold mb-0" style="font-size: 1.05rem;"><i class="fa-solid fa-robot mr-2" style="color: var(--global-theme-color);"></i>Agentic AI that actually runs</h5>
        <span class="project-tag">IEEE QRS · EASE</span>
      </div>
      <p class="small mb-2 problem-line"><strong>The problem:</strong> LLM agents look great in demos and then break in execution.</p>
      <ul class="small text-muted proof-list">
        <li><strong>AutoMAS:</strong> 82.75% Pass@1 generating working multi-agent systems, tested on 91 real-world systems</li>
        <li><strong>SelfHeal:</strong> repair rate 16.21% higher than SWE-Agent on real agent bugs</li>
        <li><strong>RAGFix:</strong> raised Llama 3-8B code-repair accuracy from 53.6% to 64.6%</li>
      </ul>
      <div class="mt-auto pt-2"><a href="{{ '/projects/6_automas/' | relative_url }}" class="small font-weight-bold section-link">Read the agent research →</a></div>
    </div>
  </div>

  <div class="col-md-6 mb-3">
    <div class="p-3 rounded h-100 system-feature-card">
      <div class="d-flex justify-content-between align-items-center mb-2">
        <h5 class="font-weight-bold mb-0" style="font-size: 1.05rem;"><i class="fa-solid fa-shield-halved mr-2" style="color: var(--global-theme-color);"></i>Deepfake detection you can defend</h5>
        <span class="project-tag">Best Poster · 137 cites</span>
      </div>
      <p class="small mb-2 problem-line"><strong>The problem:</strong> Trust &amp; safety teams need detectors that are accurate, calibrated, and fair, not just a score.</p>
      <ul class="small text-muted proof-list">
        <li><strong>ForensiX:</strong> 41 models for images, video, voice, and KYC documents behind one API, with C2PA provenance, fairness audits, and signed evidence reports</li>
        <li><strong>RuleBoost:</strong> 96.19% AUC on World Leaders, which won Best Poster at IEEE IJCB 2024</li>
        <li><strong>Personal detectors:</strong> a ~10 KB face model trained in the browser from real media alone reaches 0.989 AUC on face swaps</li>
      </ul>
      <div class="mt-auto pt-2"><a href="{{ '/projects/13_forensix/' | relative_url }}" class="small font-weight-bold section-link">See ForensiX →</a></div>
    </div>
  </div>

  <div class="col-md-6 mb-3">
    <div class="p-3 rounded h-100 system-feature-card">
      <div class="d-flex justify-content-between align-items-center mb-2">
        <h5 class="font-weight-bold mb-0" style="font-size: 1.05rem;"><i class="fa-solid fa-cubes mr-2" style="color: var(--global-theme-color);"></i>ML libraries that work on any backend</h5>
        <span class="project-tag">Keras 3 contributor</span>
      </div>
      <p class="small mb-2 problem-line"><strong>The problem:</strong> Research code gets locked into one framework, so teams rewrite it.</p>
      <ul class="small text-muted proof-list">
        <li><strong>K3Node:</strong> matches the full PyTorch Geometric public API on TensorFlow, PyTorch, and JAX, with 700+ tests per backend</li>
        <li><strong>K3IM:</strong> 50+ vision architectures for 1D, 2D, and 3D data</li>
        <li><strong>Keras-Proba:</strong> calibrated confidence and conformal prediction sets with guaranteed coverage for any trained model</li>
        <li><strong>Keras-Bio, Keras-SciML, Keras-Climate:</strong> protein, PDE, and Earth-observation models on all three backends</li>
      </ul>
      <div class="mt-auto pt-2"><a href="{{ '/projects/2_k3node/' | relative_url }}" class="small font-weight-bold section-link">Explore the libraries →</a></div>
    </div>
  </div>
</div>

<!-- Value stack: one hire covers the pipeline -->
<div class="stack-box mb-4">
  <div class="font-weight-bold mb-2" style="font-size: 1rem;">One hire, the whole pipeline</div>
  <div class="stack-grid">
    <div><span>Research</span>12 papers, 7 as first author</div>
    <div><span>Modeling</span>PyTorch, JAX, Keras 3, TensorFlow</div>
    <div><span>Systems</span>C++17, Rust, ggml, candle, CUDA, quantization</div>
    <div><span>Serving</span>REST, WebSocket, and GraphQL APIs; KV caches; Prometheus</div>
    <div><span>Deployment</span>Docker, Kubernetes, AWS, HPC/SLURM, Jetson</div>
    <div><span>Testing</span>700+ tests per backend; parity tests against reference models</div>
  </div>
</div>

<p class="sources-note mb-4">
  Figures on this site come from my peer-reviewed papers and from the published benchmarks of my open-source repositories.
</p>

<hr class="section-rule">

<div class="row">
  <div class="col-md-6 mb-4">
    <h4 class="font-weight-bold mb-3" style="font-size: 1.15rem;">Other people build on this work</h4>
    <ul class="small proof-list" style="line-height: 1.75;">
      <li><strong>Multimodaltrace</strong> (CVPR Workshops 2023) has <strong>137 citations</strong>. <strong>HolisticDFD</strong> (<em>Information Sciences</em>, Q1) has <strong>46</strong>.</li>
      <li>The <strong>Keras 3</strong> maintainers merged my <strong>20+ pull requests</strong>, including DeepLabV3Plus, Vision Transformers, and SimSiam.</li>
      <li>Students I mentored published their work: an undergraduate at <strong>IEEE BigData 2024</strong> (TransBug), another at <strong>IEEE BigData 2024</strong> (RAGFix), and a Ph.D. student at <strong>EASE 2026</strong> (SelfHeal).</li>
      <li>I mentored 3 <strong>NSF REU</strong> undergraduates (2022–2023) and designed an <strong>NSF NAIRR Edge AI workshop module</strong>.</li>
    </ul>
  </div>
  <div class="col-md-6 mb-4">
    <h4 class="font-weight-bold mb-3" style="font-size: 1.15rem;">Free to use, today</h4>
    <p class="small text-muted mb-2">Open-source and ready to install. Try them before we talk.</p>
    <ul class="small proof-list" style="line-height: 1.75;">
      <li><a href="https://github.com/anas-rz/ForensiX" target="_blank" rel="noopener noreferrer"><strong>ForensiX</strong></a>: media forensics platform (MIT) with a Colab notebook and a browser studio</li>
      <li><a href="https://github.com/anas-rz/attention-rs" target="_blank" rel="noopener noreferrer"><strong>attention-rs</strong></a>: 38+ attention mechanisms for Rust, with an interactive explorer</li>
      <li><a href="https://github.com/anas-rz/k3-node" target="_blank" rel="noopener noreferrer"><strong>K3Node</strong></a>: GNNs on any backend, with 90+ Colab notebooks</li>
      <li><a href="https://github.com/anas-rz/k3im" target="_blank" rel="noopener noreferrer"><strong>K3IM</strong></a>: 50+ vision architectures for 1D, 2D, and 3D data</li>
      <li><a href="https://github.com/anas-rz/keras-proba" target="_blank" rel="noopener noreferrer"><strong>Keras-Proba</strong></a>: uncertainty for Keras 3, <code>pip install keras-proba</code></li>
      <li><a href="https://github.com/anas-rz/keras-bio" target="_blank" rel="noopener noreferrer"><strong>Keras-Bio</strong></a>: ESM-2, ProtT5, DNABERT, HyenaDNA, and ESMFold</li>
      <li><a href="https://github.com/anas-rz/keras-sciml" target="_blank" rel="noopener noreferrer"><strong>Keras-SciML</strong></a>: FNO, DeepONet, PINN, and PINO</li>
      <li><a href="https://github.com/anas-rz/keras-climate" target="_blank" rel="noopener noreferrer"><strong>Keras-Climate</strong></a>: satellite, forecasting, and nowcasting models</li>
    </ul>
  </div>
</div>

<hr class="section-rule">

<div class="d-flex justify-content-between align-items-baseline mb-3">
  <h3 id="technical-skills" style="font-weight: 700; margin-bottom: 0;">Technical Expertise</h3>
</div>

<div class="skills-section mt-3 mb-4">
  <div class="skill-group mb-3">
    <div class="small text-uppercase font-weight-bold mb-1 skill-group-title"><i class="fa-solid fa-microchip mr-1"></i> ML Systems &amp; Inference</div>
    <div style="line-height: 2.2;">
      <span class="skill-tag">C++17</span>
      <span class="skill-tag">Rust &amp; candle</span>
      <span class="skill-tag">ggml &amp; GGUF</span>
      <span class="skill-tag">llama.cpp / llama-server</span>
      <span class="skill-tag">CUDA</span>
      <span class="skill-tag">Quantization (Q8_0, Q4_0, Q4_K)</span>
      <span class="skill-tag">FlashAttention &amp; paged KV caches</span>
      <span class="skill-tag">AVX-512 / ARM NEON</span>
      <span class="skill-tag">Weight porting &amp; parity testing</span>
    </div>
  </div>

  <div class="skill-group mb-3">
    <div class="small text-uppercase font-weight-bold mb-1 skill-group-title"><i class="fa-solid fa-brain mr-1"></i> Deep Learning &amp; AI</div>
    <div style="line-height: 2.2;">
      <span class="skill-tag">PyTorch</span>
      <span class="skill-tag">Keras 3</span>
      <span class="skill-tag">JAX</span>
      <span class="skill-tag">TensorFlow</span>
      <span class="skill-tag">Hugging Face</span>
      <span class="skill-tag">LLM agents &amp; RAG</span>
      <span class="skill-tag">Vision Transformers</span>
      <span class="skill-tag">Graph Neural Networks</span>
      <span class="skill-tag">Neural operators &amp; PINNs</span>
      <span class="skill-tag">Protein language models</span>
    </div>
  </div>

  <div class="skill-group mb-3">
    <div class="small text-uppercase font-weight-bold mb-1 skill-group-title"><i class="fa-solid fa-cloud mr-1"></i> Cloud, MLOps &amp; Infrastructure</div>
    <div style="line-height: 2.2;">
      <span class="skill-tag">AWS (S3, EC2, Lambda, SageMaker, EKS)</span>
      <span class="skill-tag">Docker</span>
      <span class="skill-tag">Kubernetes</span>
      <span class="skill-tag">Terraform</span>
      <span class="skill-tag">GitHub Actions CI/CD</span>
      <span class="skill-tag">HPC / SLURM (V100)</span>
      <span class="skill-tag">NVIDIA Jetson</span>
      <span class="skill-tag">Prometheus, InfluxDB, Grafana</span>
    </div>
  </div>

  <div class="skill-group mb-3">
    <div class="small text-uppercase font-weight-bold mb-1 skill-group-title"><i class="fa-solid fa-layer-group mr-1"></i> Full-Stack &amp; Mobile</div>
    <div style="line-height: 2.2;">
      <span class="skill-tag">Python</span>
      <span class="skill-tag">TypeScript</span>
      <span class="skill-tag">Node.js &amp; Express</span>
      <span class="skill-tag">GraphQL (Apollo)</span>
      <span class="skill-tag">FastAPI</span>
      <span class="skill-tag">React 19</span>
      <span class="skill-tag">React Native &amp; Expo</span>
      <span class="skill-tag">Flutter &amp; Dart</span>
      <span class="skill-tag">MongoDB</span>
    </div>
  </div>
</div>

<hr class="section-rule">

<div class="d-flex justify-content-between align-items-baseline mb-3">
  <h3 style="font-weight: 700; margin-bottom: 0;">Recent Milestones</h3>
  <a href="{{ '/publications/' | relative_url }}" class="small font-weight-bold section-link">All publications →</a>
</div>

<ul class="milestones-list mb-4" style="padding-left: 1.2rem; font-size: 0.95rem; line-height: 1.8;">
  <li><strong>2026:</strong> Two first-author papers accepted at <strong>IEEE QRS 2026</strong>: <em>AutoMAS</em> (generating working multi-agent systems) and <em>NeuroGenesis</em> (architecture search guided by LLMs).</li>
  <li><strong>2026:</strong> <em>SelfHeal</em>, a study of how bugs in LLM agents get fixed and a repair framework for them, accepted at <strong>EASE 2026</strong> (CORE A).</li>
  <li><strong>2026:</strong> Released <strong><a href="https://github.com/anas-rz/ForensiX" target="_blank" rel="noopener noreferrer">ForensiX</a></strong>, an open-source media forensics platform with 41 models and 250+ automated tests.</li>
  <li><strong>2026:</strong> Released <strong><a href="https://github.com/anas-rz/attention-rs" target="_blank" rel="noopener noreferrer">attention-rs</a></strong>, 38+ attention mechanisms in pure Rust with PyTorch parity, serving KV caches, and FlashAttention-2.</li>
  <li><strong>2026:</strong> Released <strong>Keras-Proba</strong>, <strong>Keras-Bio</strong>, <strong>Keras-SciML</strong>, and <strong><a href="https://anas-rz.github.io/keras-climate" target="_blank" rel="noopener noreferrer">Keras-Climate</a></strong>, multi-backend libraries for uncertainty, biology, physics, and climate.</li>
  <li><strong>2025:</strong> Published <em>LocatorGraph</em>, which finds bugs in deep learning code with graph neural networks, in <strong>Empirical Software Engineering</strong> (Q1).</li>
  <li><strong>2024:</strong> <strong>Best Poster Award</strong> at <strong>IEEE IJCB 2024</strong> for <em>RuleBoost: A Neuro-Symbolic Framework for Robust Deepfake Detection</em>.</li>
</ul>

<!-- Commitment ladder: small first step, then a conversation -->
<div class="final-cta mb-4">
  <h4 class="font-weight-bold mb-2" style="font-size: 1.15rem;">Three ways to get started</h4>
  <div class="row">
    <div class="col-md-4 mb-2"><div class="step-num">2 min</div><div class="small">Skim the selected papers below.</div></div>
    <div class="col-md-4 mb-2"><div class="step-num">10 min</div><div class="small">Run one of my <a href="{{ '/repositories/' | relative_url }}">open-source libraries</a> on your own data.</div></div>
    <div class="col-md-4 mb-2"><div class="step-num">20 min</div><div class="small">Book a call: <a href="mailto:{{ site.data.socials.email }}?subject=20-minute%20call">email me</a> with the problem you are trying to solve.</div></div>
  </div>
</div>

<style>
  .post-header { position: relative; }
  .post-header::before {
    content: "";
    position: absolute;
    inset: -90px -120px auto -120px;
    height: 460px;
    z-index: -1;
    pointer-events: none;
    background:
      radial-gradient(closest-side at 30% 45%, color-mix(in srgb, var(--global-theme-color) 13%, transparent), transparent),
      radial-gradient(closest-side at 80% 25%, color-mix(in srgb, #f59e0b 9%, transparent), transparent);
  }
  .post-header .post-title { font-size: clamp(2.4rem, 5vw, 3.3rem); }

  .hero-headline {
    font-family: var(--font-serif);
    font-size: clamp(1.6rem, 3vw, 2.05rem);
    line-height: 1.22;
    font-weight: 600;
    letter-spacing: -0.02em;
    margin: 0.3rem 0 1rem;
    color: var(--global-text-color);
  }
  .hero-headline em { font-style: italic; font-weight: 500; color: var(--global-theme-color); }
  .bio-intro .lead { color: var(--global-text-color); }

  .cta-row { display: flex; flex-wrap: wrap; gap: 10px; margin: 1.3rem 0 0.7rem; }
  .cta-btn {
    display: inline-flex;
    align-items: center;
    padding: 9px 18px;
    font-size: 0.88rem;
    font-weight: 600;
    border-radius: 999px;
    border: 1px solid var(--global-divider-color);
    background: var(--global-card-bg-color);
    color: var(--global-text-color) !important;
    text-decoration: none !important;
    box-shadow: var(--shadow-sm);
    transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
  }
  .cta-btn:hover { transform: translateY(-1px); box-shadow: var(--shadow-md); border-color: var(--global-theme-color); }
  .cta-btn.cta-primary { background: var(--global-theme-color); border-color: var(--global-theme-color); color: var(--global-hover-text-color) !important; }
  .availability-note { font-size: 0.86rem; color: var(--global-text-color-light); margin-top: 0.5rem; }

  .authority-strip { padding: 1.1rem 0 0.4rem; text-align: center; }
  .authority-label {
    font-size: 0.7rem;
    font-weight: 650;
    text-transform: uppercase;
    letter-spacing: 0.14em;
    color: var(--global-text-color-light);
    margin-bottom: 0.7rem;
  }
  .authority-items { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; font-size: 0.84rem; font-weight: 550; }
  .authority-items span {
    padding: 5px 12px;
    border-radius: 999px;
    border: 1px solid var(--global-divider-color);
    background: var(--global-card-bg-color);
  }
  .authority-items em { font-style: normal; font-weight: 500; color: var(--global-text-color-light); }

  .metric-card {
    height: 100%;
    border: 1px solid var(--global-divider-color);
    border-radius: 16px !important;
    background: var(--global-card-bg-color);
    box-shadow: var(--shadow-sm);
    transition: transform 0.25s ease, box-shadow 0.25s ease;
  }
  .metric-card:hover { transform: translateY(-3px); box-shadow: var(--shadow-md); }
  .metric-value {
    font-family: var(--font-serif);
    font-size: 2.2rem;
    font-weight: 600;
    line-height: 1.1;
    letter-spacing: -0.02em;
    color: var(--global-theme-color);
  }
  .metric-label { font-size: 0.72rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.08em; margin-top: 6px; color: var(--global-text-color-light); }

  .section-rule { border: none; border-top: 1px solid var(--global-divider-color); margin: 2.6rem 0 2.2rem; }
  .section-link { color: var(--global-theme-color) !important; text-decoration: none !important; font-weight: 600; }
  .bio-intro ~ * h3, .post h3 { font-size: 1.75rem; }

  .system-feature-card {
    border: 1px solid var(--global-divider-color);
    border-radius: 16px !important;
    background: var(--global-card-bg-color);
    box-shadow: var(--shadow-sm);
    padding: 1.4rem 1.4rem 1.2rem !important;
    display: flex;
    flex-direction: column;
    transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
  }
  .system-feature-card:hover {
    transform: translateY(-4px);
    box-shadow: var(--shadow-md);
    border-color: color-mix(in srgb, var(--global-theme-color) 35%, var(--global-divider-color));
  }
  .system-feature-card h5 { font-size: 1.02rem !important; letter-spacing: -0.01em; }
  .system-feature-card h5 i {
    display: inline-grid;
    place-items: center;
    width: 30px;
    height: 30px;
    margin-right: 10px !important;
    border-radius: 9px;
    background: var(--accent-soft);
    font-size: 0.85rem;
  }
  .problem-line { line-height: 1.6; color: var(--global-text-color-light); }
  .problem-line strong { color: var(--global-text-color); font-weight: 600; }
  .proof-list { padding-left: 1.1rem; margin-bottom: 0.4rem; line-height: 1.6; }
  .proof-list li { margin-bottom: 0.35rem; }
  .proof-list li::marker { color: var(--global-theme-color); }

  .stack-box, .final-cta {
    border: 1px solid var(--global-divider-color);
    background: linear-gradient(180deg, var(--accent-soft), transparent 140%), var(--global-card-bg-color);
    border-radius: 16px;
    padding: 1.3rem 1.5rem;
    box-shadow: var(--shadow-sm);
  }
  .stack-box > .font-weight-bold, .final-cta h4 { font-family: var(--font-serif); font-size: 1.25rem !important; font-weight: 600; }
  .sources-note { font-size: 0.8rem; color: var(--global-text-color-light); }
  .stack-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px 20px; font-size: 0.86rem; margin-top: 0.6rem; }
  .stack-grid span {
    display: block;
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--global-theme-color);
    margin-bottom: 2px;
  }
  .step-num { font-family: var(--font-serif); font-size: 1.45rem; font-weight: 600; color: var(--global-theme-color); }

  .skill-group-title { color: var(--global-text-color-light); letter-spacing: 0.1em; font-size: 0.72rem !important; }
  .skill-tag {
    display: inline-block;
    padding: 4px 12px;
    margin: 3px 2px;
    font-size: 0.84rem;
    font-weight: 500;
    border-radius: 999px;
    border: 1px solid var(--global-divider-color);
    background: var(--global-card-bg-color);
    color: var(--global-text-color);
    transition: border-color 0.15s ease, color 0.15s ease;
  }
  .skill-tag:hover { border-color: var(--global-theme-color); color: var(--global-theme-color); }
  .project-tag {
    display: inline-block;
    padding: 3px 10px;
    font-size: 0.7rem;
    font-weight: 600;
    border-radius: 999px;
    background: var(--accent-soft);
    color: var(--global-theme-color);
    white-space: nowrap;
  }
  .milestones-list li::marker { color: var(--global-theme-color); }
  .open-badge {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 4px 11px;
    border-radius: 9999px;
    font-size: 0.76rem;
    font-weight: 600;
    color: var(--global-theme-color);
    background: var(--accent-soft, rgba(67, 56, 202, 0.08));
    border: 1px solid color-mix(in srgb, var(--global-theme-color) 30%, transparent);
  }
  .pulse-dot {
    position: relative;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--global-theme-color);
  }
  .pulse-dot::after {
    content: "";
    position: absolute;
    inset: 0;
    border-radius: 50%;
    background: var(--global-theme-color);
    animation: pulse-ring 1.8s ease-out infinite;
  }
  @keyframes pulse-ring {
    from { transform: scale(1); opacity: 0.6; }
    to { transform: scale(2.8); opacity: 0; }
  }
  @media (prefers-reduced-motion: reduce) {
    .pulse-dot::after { animation: none; }
  }
</style>

<script>
  // Photo tilts gently toward the pointer (skipped for touch and reduced motion).
  (function () {
    var fig = document.querySelector(".profile figure");
    if (!fig || !window.matchMedia("(hover: hover) and (prefers-reduced-motion: no-preference)").matches) return;
    fig.addEventListener("pointermove", function (e) {
      var r = fig.getBoundingClientRect();
      var x = (e.clientX - r.left) / r.width - 0.5;
      var y = (e.clientY - r.top) / r.height - 0.5;
      fig.style.setProperty("--tilt-y", (x * 8).toFixed(2) + "deg");
      fig.style.setProperty("--tilt-x", (-y * 8).toFixed(2) + "deg");
    });
    fig.addEventListener("pointerleave", function () {
      fig.style.setProperty("--tilt-x", "0deg");
      fig.style.setProperty("--tilt-y", "0deg");
    });
  })();
</script>

<script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "Person",
    "@id": "{{ site.url }}/#person",
    "name": "Muhammad Anas Raza",
    "alternateName": ["Mohammad Anas Raza", "Muhammed Anas Raza", "Mohammed Anas Raza", "Anas Raza", "M. A. Raza", "M. Anas Raza"],
    "givenName": "Muhammad Anas",
    "familyName": "Raza",
    "jobTitle": "ML Systems & Research Engineer",
    "description": "ML Systems & Research Engineer and PhD candidate at Oakland University. Builds fast, tested, production-ready ML systems.",
    "url": "{{ site.url }}/",
    "image": "{{ site.url }}/assets/img/prof_pic_future.jpg",
    "affiliation": {
      "@type": "CollegeOrUniversity",
      "name": "Oakland University",
      "url": "https://www.oakland.edu/"
    },
    "hasOccupation": [
      { "@type": "Occupation", "name": "ML Systems & Research Engineer" },
      { "@type": "Occupation", "name": "PhD Candidate in Computer Science and Informatics, Oakland University" }
    ],
    "knowsAbout": [
      "Reliable machine learning",
      "Uncertainty quantification",
      "Model calibration",
      "Conformal prediction",
      "Bayesian deep learning",
      "Testing machine learning systems",
      "Fault localization in deep learning",
      "Automated program repair",
      "Machine learning systems",
      "ML inference",
      "LLM agents",
      "Deepfake detection",
      "Anomaly detection",
      "Graph neural networks",
      "Keras 3",
      "C++",
      "Rust"
    ],
    "sameAs": [
      "https://github.com/{{ site.data.socials.github_username }}",
      "https://www.linkedin.com/in/{{ site.data.socials.linkedin_username }}",
      "https://scholar.google.com/citations?user={{ site.data.socials.scholar_userid }}"
    ]
  }
</script>
