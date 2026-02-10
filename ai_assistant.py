"""A lightweight command-line AI assistant.

This assistant does not call external APIs; instead, it provides useful
responses for common requests (greetings, time/date, simple calculations,
and productivity prompts).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
import re
from typing import Callable


@dataclass
class Intent:
    """Represents a response intent with a trigger pattern."""

    name: str
    pattern: re.Pattern[str]
    handler: Callable[[str], str]


class AIAssistant:
    """Simple pattern-based assistant for terminal use."""

    def __init__(self) -> None:
        self.intents = [
            Intent("greeting", re.compile(r"\b(hi|hello|hey)\b", re.I), self._greet),
            Intent("time", re.compile(r"\btime\b", re.I), self._time),
            Intent("date", re.compile(r"\bdate\b", re.I), self._date),
            Intent("todo", re.compile(r"\b(todo|plan|organize|schedule)\b", re.I), self._productivity),
            Intent("calculate", re.compile(r"^\s*(calculate|calc)\s+(.+)$", re.I), self._calculate),
            Intent("help", re.compile(r"\b(help|commands)\b", re.I), self._help),
        ]

    def respond(self, message: str) -> str:
        """Return an assistant response for a user message."""
        text = message.strip()
        if not text:
            return "Please type something. You can say 'help' to see available commands."

        for intent in self.intents:
            if intent.pattern.search(text):
                return intent.handler(text)

        return (
            "I can help with greetings, time/date, planning, and calculations. "
            "Type 'help' for examples."
        )

    @staticmethod
    def _greet(_: str) -> str:
        return "Hey! I'm your AI assistant. How can I help you today?"

    @staticmethod
    def _time(_: str) -> str:
        return f"Current time: {datetime.now().strftime('%H:%M:%S')}"

    @staticmethod
    def _date(_: str) -> str:
        return f"Today's date: {datetime.now().strftime('%Y-%m-%d')}"

    @staticmethod
    def _productivity(_: str) -> str:
        return (
            "Quick productivity plan:\n"
            "1) Pick one high-impact task.\n"
            "2) Work for 25 minutes without distractions.\n"
            "3) Take a 5-minute break.\n"
            "4) Repeat and review progress."
        )

    @staticmethod
    def _help(_: str) -> str:
        return (
            "Try these commands:\n"
            "- hello\n"
            "- what is the time\n"
            "- what is the date\n"
            "- help me plan my day\n"
            "- calculate 4 * (5 + 3)"
        )

    @staticmethod
    def _calculate(message: str) -> str:
        match = re.search(r"^\s*(?:calculate|calc)\s+(.+)$", message, re.I)
        if not match:
            return "Use: calculate <expression>"

        expr = match.group(1)
        if not re.fullmatch(r"[\d\s\+\-\*/\(\)\.]+", expr):
            return "Only numbers and + - * / ( ) are allowed in calculations."

        try:
            result = eval(expr, {"__builtins__": {}}, {})
        except Exception:
            return "I couldn't evaluate that expression."
        return f"Result: {result}"


def run_cli() -> None:
    """Run an interactive assistant session."""
    assistant = AIAssistant()
    print("AI Assistant ready. Type 'exit' to quit.")

    while True:
        user_input = input("You: ")
        if user_input.strip().lower() in {"exit", "quit"}:
            print("Assistant: Goodbye!")
            break
        print(f"Assistant: {assistant.respond(user_input)}")


if __name__ == "__main__":
    run_cli()
