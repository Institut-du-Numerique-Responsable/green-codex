#!/usr/bin/env python3
"""Deterministic smoke tests for the Green Codex skill package."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
CRITERIA = ROOT / "references" / "criteria.md"
RULES = ROOT / "references" / "rules.md"
USAGE_PRACTICES = ROOT / "references" / "usage-practices.md"
AI_CHARTER = ROOT / "references" / "responsible-ai-charter.md"
THREE_U = ROOT / "references" / "three-u.md"
METADATA = ROOT / "agents" / "openai.yaml"


def require(path, text):
    contents = path.read_text(encoding="utf-8")
    if text not in contents:
        raise AssertionError(f"{path}: missing {text!r}")


def main():
    for path in (SKILL, CRITERIA, RULES, USAGE_PRACTICES, AI_CHARTER, THREE_U, METADATA):
        if not path.is_file():
            raise AssertionError(f"missing required file: {path}")
    require(SKILL, "name: green-codex")
    require(SKILL, "references/rules.md")
    require(SKILL, "Language rule routing")
    require(SKILL, "`LANG-*` section")
    require(SKILL, "A named person's advice, a quotation")
    require(SKILL, "requires a verifiable primary source linked to the exact claim")
    require(SKILL, "remove the attribution and quotation marks")
    require(SKILL, "references/usage-practices.md")
    require(SKILL, "references/token-sobriety.md")
    require(SKILL, "references/codex-token-sobriety.md")
    for name in ("token-sobriety.md", "codex-token-sobriety.md"):
        require(ROOT / "references" / name, "third-party-attributions.md")
        require(ROOT / "references" / name, "Apache-2.0")
        require(ROOT / "LICENSE", name)
        require(ROOT / "NOTICE", name)
    require(ROOT / "references" / "third-party-attributions.md", "Copyright 2026 Julius Brussee")
    require(ROOT / "LICENSES" / "Apache-2.0.txt", "Apache License")
    require(SKILL, "references/responsible-ai-charter.md")
    require(SKILL, "references/three-u.md")
    for criterion in ("RGESN", "GR491", "Opquast", "RGAA"):
        require(CRITERIA, criterion)
        require(RULES, criterion)
    for section in ("Universal rules", "Enforceable sobriety rules", "Frontend", "Backend", "Responsible AI", "Audit format"):
        require(RULES, section)
    for rule_id in ("CODE-EFF-001", "CODE-EFF-008", "CODE-EFF-012", "API-EFF-001", "API-EFF-003", "WEB-EFF-001", "DB-EFF-001", "DB-EFF-005", "DB-EFF-010", "INFRA-EFF-001", "INFRA-EFF-005", "OPS-EFF-003", "NET-EFF-002", "HW-EFF-001", "AI-EFF-001", "AI-EFF-006", "MEASURE-EFF-001", "ARCH-SERVERLESS-001", "ARCH-EDGE-001", "ARCH-MOBILE-001", "ARCH-IOT-001", "ARCH-EMBEDDED-001", "ARCH-DIST-001", "ARCH-NOSQL-001", "ARCH-DATA-001", "LANG-JAVA-001", "LANG-JAVA-005", "LANG-RUST-001", "LANG-GO-001", "LANG-PYTHON-001", "LANG-JS-001", "LANG-PHP-001", "LANG-C-001", "LANG-CPP-001", "LANG-RUBY-001", "LANG-SCALA-001", "LANG-KOTLIN-001", "LANG-ZIG-001", "LANG-NIM-001", "LANG-JULIA-001", "LANG-SHELL-001", "LANG-SQL-001", "LANG-PLSQL-001", "LANG-HTML-001", "LANG-CSS-001", "LANG-REACT-001", "LANG-VUE-001", "LANG-ANGULAR-001", "LANG-SVELTE-001", "LANG-PREACT-001", "LANG-ASTRO-001", "LANG-SOLID-001"):
        require(RULES, rule_id)
    usage_ids = (
        "USAGE-CODEX-CTX-01", "USAGE-CODEX-CTX-02", "USAGE-CODEX-CTX-03",
        "USAGE-CODEX-CTX-04", "USAGE-CODEX-CTX-05", "USAGE-CODEX-CTX-06",
        "USAGE-CODEX-BRIEF-01", "USAGE-CODEX-BRIEF-02",
        "USAGE-CODEX-MEM-01", "USAGE-CODEX-MEM-02",
        "USAGE-CODEX-VERIFY-01",
        "USAGE-CODEX-COMPUTE-01", "USAGE-CODEX-COMPUTE-02",
        "USAGE-CODEX-COMPUTE-03",
    )
    usage_contents = USAGE_PRACTICES.read_text(encoding="utf-8")
    for usage_id in usage_ids:
        require(USAGE_PRACTICES, usage_id)
    if usage_contents.count("### USAGE-CODEX-") != 15:
        raise AssertionError("usage-practices.md must contain exactly 15 identified practices")
    for codex_mechanism in (
        "`codex fork`", "`codex exec`", "`AGENTS.md`", "`/model`",
        "`/new`", "`/clear`", "`/compact`",
    ):
        require(USAGE_PRACTICES, codex_mechanism)
    for official_source in (
        "https://developers.openai.com/codex/cli/reference",
        "https://developers.openai.com/codex/guides/agents-md",
        "https://learn.chatgpt.com/docs/prompting",
        "https://learn.chatgpt.com/guides/best-practices",
        "https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.5",
    ):
        require(USAGE_PRACTICES, official_source)
    for claude_only_term in ("/rewind", "CLAUDE.md", "claude -p", "--bare", "Boris Cherny"):
        if claude_only_term in usage_contents:
            raise AssertionError(
                f"usage-practices.md contains Claude-only or unsupported term: {claude_only_term!r}"
            )
    # Codex shows this prompt as a starting point; without the mention it would not load the skill.
    require(METADATA, "$green-codex")
    # The package targets Codex only: its entry point must not send the agent to another product.
    skill_contents = SKILL.read_text(encoding="utf-8")
    for foreign_term in ("cross-agent", "Claude", "Mistral"):
        if foreign_term in skill_contents:
            raise AssertionError(f"SKILL.md contains a term foreign to Codex: {foreign_term!r}")
    if (ROOT / "references" / "green-claude-mapping.md").exists():
        raise AssertionError("the Green Claude mapping belongs in docs/, outside the installed package")
    print("Green Codex skill checks passed")


if __name__ == "__main__":
    main()
