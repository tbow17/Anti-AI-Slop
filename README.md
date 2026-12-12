# Prompt Engineering v1.0

A portable, technology-independent development standard owned by Tom Bower. Use with Claude Code, ChatGPT or another coding agent. It includes 17 mandatory instruction files, a master entry point, setup instructions, reusable project templates and an independent review brief.

## Install manually

1. Extract this folder into Documents as your canonical copy. Keep a backup and version history.
2. Copy the entire `Prompt Engineering` folder to the root of a project. Keep the folder name and numbered filenames intact. The project copy should not replace your canonical master.
3. Open `AGENT_BOOTSTRAP.md` and copy the instruction text into the AI's supported permanent/project instructions. For a repository-based coding agent you can also place that text in its recognised project instruction file (e.g. `CLAUDE.md` or `AGENTS.md` where supported); merge existing instructions deliberately rather than overwriting them.
4. Give the agent access to the project folder, and verify that it actually reads `00_READ_FIRST.md` and all 17 standards. An instruction alone does not guarantee file access or compliance. If the AI cannot access files, upload the numbered Markdown files or the separately supplied combined review document as appropriate.
5. Use the starter templates to create the project's own `Documentation/` records. Do not place live project records in the canonical Prompt Engineering folder. Consult or update the separate Obsidian/recycling systems only if available and authorised.

## Suggested layout

```text
Documents/
  Prompt Engineering/        # canonical master, owner-controlled
Project/
  Prompt Engineering/        # versioned copy of the standard
  Documentation/             # this project's records and evidence
  ...application source...   # framework-appropriate structure
```

## Ownership and updates

The numbered files and `00_READ_FIRST.md` are normative. Supporting files/templates are not alternate rules. The agent may propose changes, but only the owner approves edits to the canonical standard. Review changes, increment the version, update the changelog and deliberately refresh project copies. Do not let multiple versions silently conflict.

## Review status

The 17 substantive sections were agreed in conversation. The drafting agent consolidated overlapping rules and performed a same-agent consistency and packaging check. No independent review or real coding-agent compliance test has yet occurred. `REVIEW_BRIEF.md` contains a prompt for a fresh reviewer. No local installation, API setup, Obsidian change, repository creation or external integration has been performed by preparing this package.
