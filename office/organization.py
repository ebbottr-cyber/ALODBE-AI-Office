"""Lightweight organizational routing; no separate orchestration service."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Agent:
    id: str
    title: str
    capabilities: tuple[str, ...]
    manager: str | None = "director"

AGENTS = (
    Agent("director", "Genel mudur", ("planning", "review", "coordination"), None),
    Agent("personal", "Kisisel asistan", ("personal", "shopping", "reminders")),
    Agent("researcher", "Arastirma uzmani", ("research", "sources", "comparison")),
    Agent("business", "Is gelistirme", ("commerce", "products", "competition")),
    Agent("analyst", "Analiz uzmani", ("finance", "statistics", "data")),
    Agent("creative", "Kreatif uzman", ("content", "marketing", "design")),
    Agent("developer", "Yazilim uzmani", ("code", "testing", "github")),
    Agent("operations", "Operasyon uzmani", ("automation", "monitoring", "systems")),
)

def route(capability: str) -> Agent:
    return next((a for a in AGENTS if capability in a.capabilities), AGENTS[0])

def organization():
    return [{"id": a.id, "title": a.title, "manager": a.manager,
             "capabilities": list(a.capabilities)} for a in AGENTS]
