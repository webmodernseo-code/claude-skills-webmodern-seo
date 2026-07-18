# Contributing to Claude Skills & SEO Agent Suite

Thank you for contributing! This repository is a collection of custom skills and agent definitions optimized for development and SEO workflows.

---

## 🛠️ How to Add a New Skill

Writing a skill in this repository is not just documenting how something is done—it is **Test-Driven Development (TDD) applied to agent instructions**. Before writing a skill, follow the RED-GREEN-REFACTOR cycle.

### The Skill Development Cycle:

1. **Write the Test Scenario (RED):**
   Run a test or present a pressure scenario to an agent *without* your new skill. Note where the agent fails, makes bad decisions, or breaks rules. Document the exact loopholes or rationales the agent used.
2. **Write the Minimally Viable Skill (GREEN):**
   Create a `SKILL.md` file in a new directory named after your skill (e.g., `my-new-skill/SKILL.md`). Write specific guidelines to plug the exact gaps identified in step 1.
3. **Verify Compliance:**
   Run the test scenario again with the skill loaded. Verify that the agent now complies and passes.
4. **Refactor & Harden:**
   Find other edge cases, tighten rules, and make the instructions as concise as possible.

For a deep dive into this methodology, see the [writing-skills](file:///c:/Users/monep/OneDrive/Desktop/Tous%20mes%20dossiers/PROJET%20WEB/Claude%20skills%20webmodernseo/writing-skills/SKILL.md) guidelines.

---

## 📄 SKILL.md Formatting

All skill files MUST be named `SKILL.md` and contain a YAML frontmatter block at the very top.

### Frontmatter Specification:

```yaml
---
name: name-of-your-skill
description: A short 1-2 sentence description of when and why this skill should trigger.
user-invocable: true
argument-hint: "[optional arguments]"
license: MIT
metadata:
  author: YourName
  version: "1.0.0"
  category: development
---
```

### Folder Layout:

A complete skill folder should follow this layout:

```text
my-new-skill/
├── SKILL.md              # The core skill instructions
├── scripts/              # Helper scripts & automation
├── examples/             # Code/config examples of correct outcomes
├── resources/            # Templates, assets, or data
└── references/           # Detailed background info or standards
```

---

## 🔬 Subagent Definitions

If your skill orchestrates subagents:
1. Define the subagent instructions as a markdown file inside the `agents/` directory (e.g., `agents/my-subagent.md`).
2. Make sure the orchestrator skill (e.g. `SKILL.md`) clearly documents the triggers and delegation sequence.

---

## 🚀 Pull Request Checklist

Before submitting a Pull Request, ensure that:
- [ ] Your `SKILL.md` contains valid YAML frontmatter.
- [ ] The file path follows the `folder-name/SKILL.md` standard.
- [ ] You have run local linting on YAML frontmatter to ensure parser compatibility.
