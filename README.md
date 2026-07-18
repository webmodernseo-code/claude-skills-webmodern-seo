# 🧠 Claude Skills & SEO Agent Suite

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Category](https://img.shields.io/badge/Focus-AI%20Agent%20Engineering%20%26%20SEO-blueviolet)]()
[![Orchestrator](https://img.shields.io/badge/Main%20Orchestrator-%2Fseo-brightgreen)]()

Une suite haut de gamme d'instructions personnalisées (skills) et d'agents pour optimiser les flux de travail de développement logiciel et de référencement naturel (SEO) avec des modèles d'IA (Claude, Gemini, etc.).

---

## 📖 Table of Contents

- [Overview / Présentation](#-overview--présentation)
- [Directory Structure / Structure des répertoires](#-directory-structure--structure-des-répertoires)
- [Skill Catalog / Catalogue des Skills](#-skill-catalog--catalogue-des-skills)
  - [Agent Methodology & Engineering (13 Skills)](#1-agent-methodology--engineering-13-skills)
  - [SEO Suite (23 Skills & 18 Subagents)](#2-seo-suite-23-skills--18-subagents)
- [How It Works / Fonctionnement](#-how-it-works--fonctionnement)
- [Installation & Usage / Installation et Utilisation](#%EF%B8%8F-installation--usage--installation-et-utilisation)
- [Contributing / Contribution](#-contributing--contribution)
- [License / Licence](#-license--licence)

---

## 🌟 Overview / Présentation

This repository contains custom skills structured as markdown instructions with YAML frontmatter. These files are designed to be ingested by developer-focused agent sandboxes (such as Claude Desktop or Gemini workspace runtimes) to extend their capabilities dynamically.

Ce dépôt contient des compétences personnalisées (skills) structurées avec des entêtes YAML. Elles sont conçues pour être lues par des environnements d'agents IA (comme Claude Desktop ou Gemini) afin d'étendre dynamiquement leurs capacités et leur logique d'exécution.

---

## 📂 Directory Structure / Structure des répertoires

```text
├── .github/workflows/      # CI/CD Workflows (frontmatter format linters)
├── agents/                 # Definitions of the 18 specialized SEO subagents
├── LICENSE                 # MIT License
├── CONTRIBUTING.md         # Instructions to add/modify skills
├── README.md               # This documentation file
└── <skill-directories>/    # Self-contained skill folders (SKILL.md, scripts, etc.)
```

---

## 🛠️ Skill Catalog / Catalogue des Skills

### 1. Agent Methodology & Engineering (13 Skills)

These skills govern agent behavior, planning, debugging, and software engineering workflows.

| Skill Directory | Description |
| :--- | :--- |
| [`brainstorming`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/brainstorming/SKILL.md) | Structured software architecture ideation and spec review |
| [`dispatching-parallel-agents`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/dispatching-parallel-agents/SKILL.md) | Multi-agent parallel task execution & map-reduce patterns |
| [`executing-plans`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/executing-plans/SKILL.md) | Robust plan execution, feedback handling, and checkpoints |
| [`finishing-a-development-branch`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/finishing-a-development-branch/SKILL.md) | Branch cleanup, pull request preparation, and final checks |
| [`receiving-code-review`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/receiving-code-review/SKILL.md) | Processing reviewer feedback and applying non-contiguous edits |
| [`requesting-code-review`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/requesting-code-review/SKILL.md) | Structuring changes and writing diffs for peer review |
| [`subagent-driven-development`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/subagent-driven-development/SKILL.md) | Orchestrating browser & terminal subagents with clear tasks |
| [`systematic-debugging`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/systematic-debugging/SKILL.md) | Reproducing errors, root cause analysis, and safety validations |
| [`test-driven-development`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/test-driven-development/SKILL.md) | Writing tests first, validating failing tests, and refactoring |
| [`using-git-worktrees`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/using-git-worktrees/SKILL.md) | Managing multiple feature branches simultaneously via worktrees |
| [`using-superpowers`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/using-superpowers/SKILL.md) | Deep learning, framework mastering, and advanced shell utilization |
| [`writing-plans`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/writing-plans/SKILL.md) | Writing technical specifications, milestone definitions, and implementation plans |
| [`writing-skills`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/writing-skills/SKILL.md) | Writing, updating, and verifying custom skills using TDD |

#### 🔄 The Software Engineering Lifecycle / Le cycle de développement logiciel :

Ces compétences guident l'agent IA pas à pas à travers les différentes phases d'un cycle de développement logiciel moderne et robuste :

1. **Exploration & Cadrage (Discovery)**
   - **[`using-superpowers`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/using-superpowers/SKILL.md)** : Établit la base de communication avec l'utilisateur et assure que l'agent recherche et applique les bons "skills" avant de poser des questions ou de proposer du code.
   - **[`brainstorming`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/brainstorming/SKILL.md)** : Permet d'explorer l'espace d'une solution de façon créative et collaborative avec l'utilisateur afin de définir les contraintes, architectures et exigences fonctionnelles avant toute modification de fichier.

2. **Planification & Isolation (Planning)**
   - **[`writing-plans`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/writing-plans/SKILL.md)** : Structure l'analyse sous forme d'un plan d'implémentation technique détaillé contenant des objectifs clairs, des étapes vérifiables et des points de contrôle pour approbation utilisateur.
   - **[`using-git-worktrees`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/using-git-worktrees/SKILL.md)** : Assure la création d'environnements de travail Git isolés (worktrees) pour travailler sur plusieurs fonctionnalités en parallèle sans polluer la branche principale.

3. **Exécution & Parallélisation (Execution)**
   - **[`executing-plans`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/executing-plans/SKILL.md)** : Fournit un cadre pour l'exécution méthodique du plan d'implémentation approuvé, avec gestion des erreurs et des réajustements en cours de route.
   - **[`dispatching-parallel-agents`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/dispatching-parallel-agents/SKILL.md)** : Permet d'accélérer l'exécution en déléguant des tâches indépendantes et sans dépendances séquentielles à d'autres sous-agents exécutés en parallèle.
   - **[`subagent-driven-development`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/subagent-driven-development/SKILL.md)** : Coordonne les tâches complexes (comme les interactions avec un navigateur ou les scripts terminaux complexes) confiées aux agents secondaires.

4. **Implémentation & Tests (Coding & Testing)**
   - **[`test-driven-development`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/test-driven-development/SKILL.md)** : Impose d'écrire des tests unitaires/d'intégration *avant* le code de production (cycle rouge-vert-refactoriser), garantissant un code robuste et sans régression.
   - **[`systematic-debugging`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/systematic-debugging/SKILL.md)** : Approche scientifique pour reproduire les bugs, analyser la pile d'exécution, identifier les causes profondes et appliquer des correctifs sûrs.

5. **Revue de Code & Validation (Review)**
   - **[`requesting-code-review`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/requesting-code-review/SKILL.md)** : Prépare le code et structure la demande de revue avec des diffs clairs et explicatifs.
   - **[`receiving-code-review`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/receiving-code-review/SKILL.md)** : Gère le retour de revue avec rigueur technique et évite l'accord de façade ("blind compliance"), validant soigneusement chaque suggestion.
   - **[`writing-skills`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/writing-skills/SKILL.md)** : Un cadre pour pérenniser les apprentissages en créant et documentant de nouvelles compétences de manière testable.

6. **Livraison (Delivery)**
   - **[`finishing-a-development-branch`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/finishing-a-development-branch/SKILL.md)** : Clôture proprement le cycle en guidant la fusion de branches, la préparation finale de Pull Request, et le nettoyage de l'espace de travail.

---

### 2. SEO Suite (23 Skills & 18 Subagents)

This modular SEO framework performs highly-targeted analysis of performance, indexation, structures, local SEO, schemas, and content strategies.

#### Core Orchestrator
- **[`seo`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo/SKILL.md)**: Universal orchestrator. Analyzes business type, triggers parallel subagents, and synthesizes results.

#### Specialized SEO Modules
- **[`seo-audit`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-audit/SKILL.md)**: Orchestrates full website audits.
- **[`seo-technical`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-technical/SKILL.md)**: Core Web Vitals, indexability, redirects, site speeds, and architecture.
- **[`seo-content`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-content/SKILL.md)**: On-page SEO, keyword targeting, readability, and E-E-A-T quality signals.
- **[`seo-content-brief`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-content-brief/SKILL.md)**: Generates highly optimized briefs for writers.
- **[`seo-schema`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-schema/SKILL.md)**: Checks, validates, and generates Schema.org JSON-LD structured data.
- **[`seo-sitemap`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-sitemap/SKILL.md)**: Crawls and audits sitemaps (completeness, canonicalization).
- **[`seo-images`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-images/SKILL.md)**: Audit alt tags, layout shifts, file size, formats, and SERP visibility.
- **[`seo-local`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-local/SKILL.md)**: Google Business Profile (GBP) audit, local review signals, citation counts.
- **[`seo-maps`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-maps/SKILL.md)**: Maps grid ranking, location authority, geo-rankings.
- **[`seo-geo`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-geo/SKILL.md)**: Optimization for Generative Search (AI Overviews, ChatGPT, Perplexity).
- **[`seo-hreflang`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-hreflang/SKILL.md)**: Multi-regional and multilingual SEO settings and signals.
- **[`seo-google`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-google/SKILL.md)**: Pulls data from Search Console, PageSpeed Insights, and GA4 APIs.
- **[`seo-backlinks`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-backlinks/SKILL.md)**: Backlink profiles analysis (Moz, Bing, CC, DataForSEO).
- **[`seo-cluster`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-cluster/SKILL.md)**: Semantic clustering, anchor maps, pillar structure mapping.
- **[`seo-sxo`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-sxo/SKILL.md)**: User persona search journeys, UX friction detection.
- **[`seo-drift`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-drift/SKILL.md)**: Compares current SEO state to a saved baseline to detect changes.
- **[`seo-ecommerce`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-ecommerce/SKILL.md)**: Optimized for e-commerce stores (product feeds, Shopify schema).
- **[`seo-flow`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-flow/SKILL.md)**: Runs FLOW framework stages (Find, Leverage, Optimize, Win).
- **[`seo-plan`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-plan/SKILL.md)**: Drafts long-term SEO roadmaps and implementation sprints.
- **[`seo-programmatic`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-programmatic/SKILL.md)**: Design, scalability, and template validation for programmatic SEO.
- **[`seo-competitor-pages`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-competitor-pages/SKILL.md)**: Design comparisons and strategy against primary industry competitors.
- **[`seo-image-gen`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-image-gen/SKILL.md)**: Guidelines for generating high-quality blog post feature images and visual assets.
- **[`seo-dataforseo`](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/seo-dataforseo/SKILL.md)**: Live Google SERP and keyword data fetching via DataForSEO MCP.

---

## ⚙️ How It Works / Fonctionnement

1. **Auto-Discovery**: When your agent launches, it reads the `.agents` (or user configuration) root and scans all subdirectories containing `SKILL.md`.
2. **Dynamic Ingestion**: The agent loads the YAML frontmatter headers (e.g. `name: seo`, `description: "..."`) to register triggers.
3. **Orchestration**: For complex tasks, skills like `seo` dispatch specific tasks in parallel to secondary agents (defined in `agents/`), which process the tasks and return results for synthesis.

---

## ⚙️ Installation & Usage / Installation et Utilisation

### 1. Requirements

Make sure you have python dependencies installed for scripts to work (Google report engines, backlinks, sitemaps):

```bash
pip install -r seo/requirements.txt
```

### 2. Registering Skills in Claude Desktop / Gemini

Simply copy the folders of the skills you wish to use into the agent's customization directory. For example, on Windows:

```text
C:\Users\<username>\.gemini\config\skills\
```

Or reference them in your config file (e.g., `skills.json`):

```json
{
  "entries": [
    { "path": "path/to/claude-skills-webmodern-seo" }
  ]
}
```

---

## 🤝 Contributing / Contribution

Please read [CONTRIBUTING.md](CONTRIBUTING.md) to understand the TDD cycle required before submitting changes or adding new skills to the repository.

---

## 📄 License / Licence

This repository is licensed under the **MIT License**. For details, see the [LICENSE](LICENSE) file.
