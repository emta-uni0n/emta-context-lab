"""Build prompt-ready context packs from files."""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class ContextItem:
    path: str
    text: str
    tokens: int

@dataclass(frozen=True)
class ContextPack:
    root: str
    items: tuple[ContextItem, ...]
    budget: int

    @property
    def tokens(self) -> int:
        return sum(item.tokens for item in self.items)

    def render(self) -> str:
        parts = [f"# Context Pack: {self.root}", f"Token estimate: {self.tokens}/{self.budget}"]
        for item in self.items:
            parts.append(f"\n## {item.path}\n\n```text\n{item.text.rstrip()}\n```")
        return "\n".join(parts) + "\n"

def estimate_tokens(text: str) -> int:
    return max(1, round(len(text.split()) * 1.3)) if text.strip() else 0

def build_pack(paths: list[str | Path], budget: int = 4000) -> ContextPack:
    items: list[ContextItem] = []
    used = 0
    for raw in paths:
        path = Path(raw)
        text = path.read_text(encoding="utf-8")
        tokens = estimate_tokens(text)
        if used + tokens > budget and items:
            break
        items.append(ContextItem(str(path), text, tokens))
        used += tokens
    return ContextPack(root=str(Path.cwd()), items=tuple(items), budget=budget)
