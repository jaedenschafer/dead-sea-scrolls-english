# Contributing

Corrections are the most useful contribution, especially from people who read
Hebrew, Aramaic or Ethiopic.

## Reporting a problem

Open an issue and include:

1. The reference (for example `Community Rule 7:9`).
2. What the text says now.
3. What you think it should say, and why. A line of Hebrew or a pointer to a
   published discussion helps a lot.

## Proposing a change

1. Edit only `data/json/<slug>.json`.
2. Run `python3 scripts/build.py` to regenerate the derived files.
3. Run `python3 scripts/build.py --check`.
4. Open a pull request that explains the change.

## Ground rules

- Do not paste text from copyrighted translations. Changes must be your own
  wording or from a public-domain source, and you agree to release them under
  the license of the file you are editing.
- Keep the bracket conventions in the README.
- 1 Enoch and Jubilees reproduce Charles's 1913 text. Fix transcription errors
  there, but do not modernize his wording.
