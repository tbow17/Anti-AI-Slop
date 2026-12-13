# Optional local installer

Extract the skill ZIP. Run `python <framework>/11-CLI/Commands/anti_ai_slop.py install --destination <chosen-skills-directory>/anti-ai-slop`. The tool checks source integrity and copies into a new directory only; it refuses existing paths and does not edit settings, install dependencies or detect/enable your agent. Choose a directory your host documents as a skill location, then verify discovery manually. `doctor` checks the package, not the host UI. Python 3.10+; no network. For app uploads, use the ZIP instead.
