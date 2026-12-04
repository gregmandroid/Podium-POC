"""Memory — short-term in RAM, long-term in ChromaDB (see tools/rag.py).

v1: keep it simple and inspectable. No hidden state.
"""
from collections import deque


class Memory:
    def __init__(self, max_turns: int = 10):
        self._turns = deque(maxlen=max_turns)

    def add(self, user: str, assistant: str):
        self._turns.append((user, assistant))

    def recent(self) -> str:
        return "\n".join(f"User: {u}\nAssistant: {a}" for u, a in self._turns)
