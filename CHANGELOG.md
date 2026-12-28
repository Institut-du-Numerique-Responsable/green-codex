# Changelog

## Unreleased

### Security contact

- Publish `/.well-known/security.txt`: the Pages workflow skipped hidden folders, so the
  address listed in the sitemap returned 404.
- Rewrite the file in the RFC 9116 format, with a contact address that exists.

### User and contributor guide

- Add a guide of 12 pages in French and English in `docs/guide/`: installation, findings,
  recipes, languages, frameworks, token sobriety, FAQ, contribution, rules and architecture.
- `scripts/build_guide.py` writes its HTML pages when the site is deployed;
  `scripts/publish-wiki.py` copies the same sources to the GitHub wiki.
- `scripts/test_guide.py` runs in CI. It reports a missing translation, a broken internal link,
  a stale rule count or a page absent from the sitemap.

### README in four languages

- Restructure the README: quick start first, example requests, the catalogue by family,
  then guides, checks, limits and sources. Add German and Spanish translations.
- Add an example image (request, finding, closing summary) in each README language,
  written by `scripts/render-readme-examples.py`.
- The example in the README, its image and the website shows a judgement about the need
  (a dashboard refreshed every 5 seconds) instead of a `SELECT *` finding, which a static
  checker already reports.
- Update the badges: release, validation, rule count, Codex, languages, licence, website.
- `scripts/check-metadata.py` compares the three translations with the English README.
- The stale workflow now exempts the labels that exist (`help wanted`, `good first issue`).
  Labels used by Dependabot and the stale workflow are created in the repository, with
  `rules`, `skill`, `website` and `translation` for triage.

## 1.1.0 - 2026-12-19

### Skill audit fixes

- Lower the fixed context cost: `SKILL.md` now carries the short form of the expression
  rules and of the seven mandatory token rules. `expression.md` loads before persistent
  text, `token-sobriety.md` when the task concerns context, operations or model choice.
- Request the closing NR summary when a rule was applied or assessed, or after an explicit
  `$green-codex` invocation. A simple answer with no applicable rule needs none. This
  removes the conflict with the rule that a simple answer needs no record.
- The optional `Stop` hook no longer requests a summary because an answer cites a rule ID.
  It acts on an armed turn or on a summary heading.
- `agents/openai.yaml`: the default prompt mentions `$green-codex`.
- Move `green-claude-mapping.md` to `docs/`. The installed package targets Codex only and
  keeps the provenance notes in `sources.md` and `reuse-rights.md`.
- The scanner names its three checked patterns when it finds nothing. It now asks for a
  review of `SELECT table.*` and of `SELECT * FROM` embedded in Go, Java, JavaScript,
  Kotlin, PHP, Python, Ruby, Rust, Scala and TypeScript files. These signals never fail a run.
- Limit the expression rules and the README to Codex; the ChatGPT reuse note is removed.

### Website and README

- The website shows a sample NR summary, the catalogue by family (388 IDs), update, hook,
  static check and removal steps, frequent questions and the changes of this version,
  in French and English.
- Both READMEs document how to update an existing installation.

### French README

- Add `README.fr.md`, a French translation of the README, with a language switch at the top
  of both files. The French website now links to the French installation guide.
- The English website marks the Codex sobriety guide and third-party attributions as French.
- Any change to one README must be carried over to the other.

### Bilingual website and documentation counts

- Add an English version of the website at `/en/`, linked from the French page with
  `hreflang` alternates, a language switch and sitemap entries. French stays the default.
- Correct `evals/README.md`: the catalogue holds 37 scenarios, not 33. The evaluation test
  now fails if the stated count differs from `evals/cases.json`.
- Update `docs/ai.txt`: current skill structure, the 388 project IDs by family, the CC BY-SA
  licence of the adapted guides, and examples without invented percentages.

### Green Claude alignment

- Map all 277 Green Claude 1.5.0 rules to Green Codex in `green-claude-mapping.md`: covered,
  rewritten or adapted to Codex. No rule had to be excluded.
- Add 63 rewritten rules and practices, including the new `LANG-CSHARP-*` and `LANG-SWIFT-*`
  families, `CODE-EFF-017` for event-driven waiting and `USAGE-CODEX-BRIEF-03`.
- Widen the skill trigger to file formats, network requests, assets, loops, caching,
  pagination, dependencies and framework or model choices, and add default sobriety reflexes.
- Add `test_green_claude_mapping.py` to CI.

### Installation walkthrough

- Add a silent, locally generated 50-second installation video with native playback
  controls, no autoplay or preloading, and an accessible command transcript.
- Align first-install instructions with the documented personal skills location
  `~/.agents/skills`, include prerequisites and distinguish the Codex prompt from shell commands.


### Site Green Codex

- Rework the landing page around the INR identity, with a local INR logo, blue and
  teal palette, French content and direct access to installation, rules and evidence.
- Keep the page static with no JavaScript or remote fonts; add responsive layouts,
  a skip link and visible keyboard focus. Include token sobriety and licence updates.

### Third-party attribution

- Credit Julius Brussee and Caveman for inspiration and adapted token sobriety rules.
  Preserve the copyright, Apache-2.0 terms, INR modification notice and independence
  statement in the packaged references, NOTICE and license scopes. Document the
  consulted upstream revision and the remaining source-version provenance gap.

### Token sobriety

- Clarify evidence freshness, safe compression, targeted edits, dependency ordering,
  required checks and stopping conditions. Document Codex-specific application with
  verified CLI capabilities, source links and complete-task measurement boundaries.

- Add NR-TOK-001 through NR-TOK-030 for development agents, with mandatory rules,
  default recommendations and capability-dependent model, cache and measurement actions.
- Connect the skill and closing summary to the shared reference, preserve existing
  Codex practice identifiers and avoid counting overlapping savings twice.
- Register NR-TOK identifiers in the summary validator and verify catalogue coverage
  and CLI acceptance. Token and cost metrics remain externally supplied evidence.

### Expression and commit messages

- Add shared editorial instructions for Codex and ChatGPT in every language, with
  direct wording, prohibited rhetorical constructions and no Unicode U+2014 character.
- Require commit messages to explain the change and its reason, record actual
  verification, and match the committed diff, including merge and squash messages.
- Route the skill and repository guidance to the shared reference and document manual
  reuse in ChatGPT. Model adherence still requires review of actual responses.

### NR rules, reporting and hooks

- Add the five NR charter axes, 18 BP-AIR practices, 48 stakeholder maturity questions
  and 41 questions observed on the RIA31 site. Document source versions, coverage limits
  and the difference between RIA31 and the EU AI regulation.
- Record attribution and reuse terms, including CC BY-SA 4.0 for the three adapted guides.
  Clarify that paraphrasing does not remove licence duties.
- Translate charter expectations into actions for programming languages and natural-language
  tasks. Separate verifiable checks, missing evidence, human decisions and exclusions.
- Consolidate overlapping rules without breaking existing identifiers or counting findings twice.
- Add the portable NR summary command, with task records, evidence pointers and fresh static findings.
- Add optional UserPromptSubmit and Stop hooks to check summary structure and request at most
  one correction. Provide an installer with configuration backup and require Codex trust review.
  The hook does not authenticate evidence; implicit use without recognised signals is not detected.
- Expand the evaluation catalogue from 25 to 33 scenarios and add tests for reference coverage,
  summary records and hook behaviour. Catalogue validation does not prove model performance.
- Update the README, public site and assistant summary; remove unsupported percentage savings.
- Complete contribution and evaluation instructions, with diagrams explaining verification boundaries.

### Earlier changes pending release

- Fix SQL existence-test and JSX example false positives; template media requires review.
- Separate evaluation format checks from bound semantic verdicts, with optional strict mode.
- Make verification proportional, consolidate three aliases and clarify 3U/charter routing.
- Add counterexamples and specific semantic criteria to all evaluation scenarios.

- Start service assessments with realistic 3U tests (utile, utilisé, utilisable);
  keep the full AI charter as an on-demand reference rather than a daily checklist.

- Map the INR/ISIT responsible AI charter to scoped daily actions, ten human,
  ethical and trust rules, and existing environmental rules.
- Add seven behavioural scenarios for charter application and evidence limits,
  including a control against unnecessary organisational audits.

- Require primary sources for named attributions and quotations in skill guidance.
- Add 14 responsible-use practices adapted to Codex, without unsupported personal attribution.

## 1.0.0 - 2026-09-01

- Initial Green Codex skill package.
- Green IT rules covering RGESN, GR491, Opquast, and RGAA.
- Deterministic package smoke tests and GitHub Actions validation.
- Contribution, security, and code of conduct documentation.
