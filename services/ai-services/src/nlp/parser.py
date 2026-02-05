from __future__ import annotations

import re
from dataclasses import dataclass, asdict
from typing import List, Dict


@dataclass
class ParsedCommand:
    action: str
    target: str
    text: str | None = None
    label: str | None = None
    value: str | None = None
    condition: str | None = None
    url: str | None = None

    def to_dict(self) -> Dict[str, str]:
        return {k: v for k, v in asdict(self).items() if v is not None}


class CommandParser:
    """Rule-based MVP parser for Indonesian and English commands."""

    def parse(self, text: str, language: str = "id") -> List[Dict[str, str]]:
        lines = [line.strip() for line in text.splitlines() if line.strip() and not line.strip().startswith("#")]
        commands: List[Dict[str, str]] = []

        for line in lines:
            parsed = self._parse_line(line, language)
            if parsed:
                commands.append(parsed.to_dict())

        return commands

    def _parse_line(self, line: str, language: str) -> ParsedCommand | None:
        if language == "en":
            return self._parse_en(line)
        return self._parse_id(line)

    def _parse_id(self, line: str) -> ParsedCommand | None:
        if m := re.match(r'^klik(?: tombol)?\s+"([^"]+)"$', line, re.IGNORECASE):
            return ParsedCommand(action="click", target="button", text=m.group(1))

        if m := re.match(r'^isi\s+"([^"]+)"\s+dengan\s+"([^"]+)"$', line, re.IGNORECASE):
            return ParsedCommand(action="fill", target="input", label=m.group(1), value=m.group(2))

        if m := re.match(r'^pastikan\s+"([^"]+)"\s+terlihat$', line, re.IGNORECASE):
            return ParsedCommand(action="assert", target="text", value=m.group(1), condition="visible")

        if m := re.match(r'^buka\s+url\s+"([^"]+)"$', line, re.IGNORECASE):
            return ParsedCommand(action="navigate", target="page", url=m.group(1))

        return None

    def _parse_en(self, line: str) -> ParsedCommand | None:
        if m := re.match(r'^click(?: button)?\s+"([^"]+)"$', line, re.IGNORECASE):
            return ParsedCommand(action="click", target="button", text=m.group(1))

        if m := re.match(r'^fill\s+"([^"]+)"\s+with\s+"([^"]+)"$', line, re.IGNORECASE):
            return ParsedCommand(action="fill", target="input", label=m.group(1), value=m.group(2))

        if m := re.match(r'^assert\s+"([^"]+)"\s+is\s+visible$', line, re.IGNORECASE):
            return ParsedCommand(action="assert", target="text", value=m.group(1), condition="visible")

        if m := re.match(r'^open\s+url\s+"([^"]+)"$', line, re.IGNORECASE):
            return ParsedCommand(action="navigate", target="page", url=m.group(1))

        return None


parser = CommandParser()
