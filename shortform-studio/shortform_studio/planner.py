"""Generate a practical short-form video production brief from a topic."""
from dataclasses import asdict, dataclass
import json
import re
from typing import Optional


@dataclass
class VideoBrief:
    topic: str
    audience: str
    duration_seconds: int
    angle: str
    hook: str
    beats: list[str]
    call_to_action: str
    production_notes: list[str]

    def to_dict(self) -> dict:
        return asdict(self)


def _clean(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def create_brief(
    topic: str,
    audience: str = "general audience",
    duration_seconds: int = 45,
    angle: Optional[str] = None,
    call_to_action: str = "Follow for more.",
) -> VideoBrief:
    """Create a reusable video outline. This is a planning template, not an AI scriptwriter."""
    topic = _clean(topic)
    audience = _clean(audience)
    call_to_action = _clean(call_to_action)
    if not topic:
        raise ValueError("topic must not be empty")
    if not 15 <= duration_seconds <= 180:
        raise ValueError("duration_seconds must be between 15 and 180")
    if not audience:
        raise ValueError("audience must not be empty")
    angle = _clean(angle or f"A surprising, evidence-led take on {topic}")
    hook = f"Most people overlook this about {topic}..."
    beats = [
        f"0–3s | Hook: {hook}",
        f"3–10s | Context: explain why {topic} matters to {audience}.",
        f"10–{max(15, duration_seconds - 12)}s | Main point: develop the angle — {angle}.",
        f"{max(15, duration_seconds - 12)}–{duration_seconds - 5}s | Payoff: give one concrete example, fact, or takeaway.",
        f"Final 5s | Close: deliver the takeaway and CTA.",
    ]
    notes = [
        "Put the subject or key visual on screen immediately.",
        "Use captions; keep each caption short and readable.",
        "Change the visual, crop, or on-screen information every 2–4 seconds.",
        "Verify factual claims and add source notes before publishing.",
        "Keep music and footage licensed or otherwise authorized.",
    ]
    return VideoBrief(topic, audience, duration_seconds, angle, hook, beats, call_to_action, notes)


def format_markdown(brief: VideoBrief) -> str:
    lines = [
        f"# Video brief: {brief.topic}",
        "",
        f"- **Audience:** {brief.audience}",
        f"- **Target length:** {brief.duration_seconds} seconds",
        f"- **Creative angle:** {brief.angle}",
        "",
        "## Hook",
        brief.hook,
        "",
        "## Story beats",
        *[f"- {beat}" for beat in brief.beats],
        "",
        "## Call to action",
        brief.call_to_action,
        "",
        "## Production checklist",
        *[f"- [ ] {note}" for note in brief.production_notes],
        "",
    ]
    return "\n".join(lines)


def format_json(brief: VideoBrief) -> str:
    return json.dumps(brief.to_dict(), indent=2, ensure_ascii=False)
