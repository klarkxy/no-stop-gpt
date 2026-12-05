<div align="center">

# No, Stop! GPT!

[![Agent Skill](https://img.shields.io/badge/Agent-Skill-22c55e?style=flat-square)](./skills/no-stop-gpt/SKILL.md)
[![License: SATA 2.1 (modified)](https://img.shields.io/badge/License-SATA%202.1%20%28modified%29-0f172a?style=flat-square)](./LICENSE.txt)

[简体中文](./README.zh-CN.md)

<img src="./assets/mascot.png" alt="No, Stop! GPT! mascot — GPT-chan caught mid-over-engineering" width="240">

</div>

An agent skill that keeps coding agents from adding unnecessary abstractions, duplicate state, silent fallbacks, and bloated UI copy.

## Features

- **Prevent**: Reuse existing code and dependencies first; choose the design with fewer concepts while delivering the full requirement.
- **Audit**: Read-only complexity review with evidence-backed `keep / remove / downgrade / decide` findings.
- **Sweep**: Scoped simplification and aggressive legacy cleanup — delete dead paths, repair callers, chase newly unused code, and verify behavior.
- **Less is more**: Trim redundant frontend subtitles, hint cards, and commentary while preserving essential labels, errors, and recovery steps.

## Install

Using the [skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add klarkxy/no-stop-gpt
```

Or copy the entire `skills/no-stop-gpt/` directory (`SKILL.md`, `references/`, `agents/`, and `LICENSE.txt`) into your agent's skill directory. When upgrading manually, replace the whole directory so retired reference files are removed.

## Usage

Invoke `no-stop-gpt` explicitly or let a compatible agent auto-discover it:

| Mode | Example prompt | Behavior |
| --- | --- | --- |
| **Prevent** | "Implement this feature using no-stop-gpt." | Apply simplicity and reuse principles while implementing. |
| **Audit** | "Review this diff for overengineering." | Read-only findings with evidence; no edits. |
| **Sweep** | "Simplify this subsystem and remove unnecessary code." | Delete obsolete paths, fix dependencies, and verify. |
| **Less is more** | "Use no-stop-gpt: Less is more. Reduce text on this screen." | Strip redundant UI copy without losing clarity. |

Read-only review requests never edit files; explicit implementation or cleanup requests authorize changes within that scope. Full decision rules and on-demand guides live in [SKILL.md](./skills/no-stop-gpt/SKILL.md).

## Repository Structure

```text
skills/no-stop-gpt/
├── SKILL.md                # Skill entrypoint and routing rules
├── agents/openai.yaml      # Agent interface metadata
├── LICENSE.txt             # Bundled license for standalone installation
└── references/             # On-demand guides (heuristics, antipatterns, sweep, legacy cleanup, UI copy, sources)
scripts/
└── lint_skill.py           # Skill structure, encoding, license sync, and local link checks
```

## Validation

```bash
python3 scripts/lint_skill.py
```

## Credits & References

Adapted from community practices and classic software design literature — see [references/sources.md](./skills/no-stop-gpt/references/sources.md) for the full bibliography and attribution.

## License

[SATA 2.1 (modified)](./LICENSE.txt), based on the [original SATA license](https://github.com/zTrix/sata-license).
