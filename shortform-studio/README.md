# Shortform Studio

A small, dependency-free Python toolkit that turns a video topic into a structured short-form production brief. It is designed for creators who want a repeatable starting point for hooks, story beats, calls to action, and editing checklists.

> **Status:** early prototype (v0.1.0). The output is a planning template, not a substitute for research, fact-checking, or creative judgment.

## Features

- Generate a video brief from a topic, audience, duration, and creative angle.
- Export readable Markdown or machine-readable JSON.
- Use it as a Python library or command-line tool.
- No third-party runtime dependencies.

## Quick start

Requires Python 3.9 or newer.

```bash
git clone https://github.com/YOUR-USERNAME/shortform-studio.git
cd shortform-studio
python -m pip install -e .
shortform-studio "Did this artist change rap?" --audience "music fans" --duration 50 --cta "Follow for more music debates."
```

Save a Markdown brief:

```bash
shortform-studio "How creators use AI" --duration 60 --output video-brief.md
```

Export JSON:

```bash
shortform-studio "How creators use AI" --format json --output video-brief.json
```

## Use as a Python library

```python
from shortform_studio.planner import create_brief, format_markdown

brief = create_brief(
    topic="How creators use AI",
    audience="short-form video creators",
    duration_seconds=60,
    angle="Show three practical ways to reduce repetitive work",
    call_to_action="Follow for more creator tools.",
)
print(format_markdown(brief))
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Roadmap

- [ ] Add configurable hook styles (curiosity, contrast, question, story).
- [ ] Add optional source/research notes to each story beat.
- [ ] Add platform presets for TikTok, Reels, and Shorts.
- [ ] Add a simple web interface.
- [ ] Add localization support.

## Contributing

Issues and pull requests are welcome. For substantial changes, open an issue first to discuss the proposal. Please include tests for new behavior and keep the core package dependency-free where practical.

## Responsible use

Check facts before publishing, respect copyright and licensing, and avoid presenting generated outlines as verified reporting.

## License

MIT. See [LICENSE](LICENSE).
