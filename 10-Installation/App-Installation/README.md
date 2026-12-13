# App installation

1. Download the skill ZIP. Inspect its contents; it contains a single `anti-ai-slop/` folder with `SKILL.md` at its root, the framework, local examples and optional scripts.
2. In an app that offers custom skill upload, upload the ZIP and enable the skill. In Claude, code execution must be enabled; the documented route is Customize > Skills; in eligible ChatGPT workspaces, Plugins > Skills > Add > Upload from your computer. Current ChatGPT help lists eligible Business, Enterprise, Healthcare and Edu workspaces; do not assume consumer Plus/Pro has that feature. Menus and permissions can vary.
3. In a fresh project conversation say “Use Anti-AI-Slop for this software task. Read START_HERE.md and the core; load only relevant modules.” Ask for the version and active phase in the first progress record.
4. If custom skills are unavailable, use manual project attachment or a folder the agent can actually access. A ZIP alone is not automatically executed. Verify access with a small read, and check whether scripts, browsing, persistence and review are supported.
5. If the app cannot preserve state, save the concise project recovery record yourself between sessions. Without script support, gates are advisory; do not claim enforced compliance.

Sources: https://agentskills.io/specification ; https://support.claude.com/en/articles/12512198-how-to-create-custom-skills ; https://help.openai.com/en/articles/20001066-skills-in-chatgpt . Checked 2026-12-12. Package layout is locally tested; app import and automatic triggering have not been tested.

For a fresh installation, use [the app acceptance checklist](Acceptance-Checklist.md). Do not advertise app compatibility until that checklist has been exercised in the actual host.
