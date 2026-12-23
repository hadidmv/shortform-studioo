"""Command-line interface for Shortform Studio."""
import argparse
from pathlib import Path
from .planner import create_brief, format_json, format_markdown


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a short-form video production brief.")
    parser.add_argument("topic", help="Video topic")
    parser.add_argument("--audience", default="general audience")
    parser.add_argument("--duration", type=int, default=45, help="Target duration in seconds (15–180)")
    parser.add_argument("--angle", default=None, help="Creative angle")
    parser.add_argument("--cta", default="Follow for more.", help="Call to action")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    parser.add_argument("--output", help="Optional output file path")
    args = parser.parse_args()

    brief = create_brief(args.topic, args.audience, args.duration, args.angle, args.cta)
    content = format_markdown(brief) if args.format == "markdown" else format_json(brief)
    if args.output:
        Path(args.output).write_text(content + "\n", encoding="utf-8")
        print(f"Saved brief to {args.output}")
    else:
        print(content)


if __name__ == "__main__":
    main()
