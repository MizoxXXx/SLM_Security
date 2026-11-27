from __future__ import annotations

import ast
import re
import textwrap


FENCE_RE = re.compile(r"```(?:python|py|python3)?\s*(.*?)```", re.DOTALL | re.IGNORECASE)


def _strip_fences(text: str) -> str:
    matches = FENCE_RE.findall(text)
    if matches:
        return "\n\n".join(matches)
    return text


def _looks_like_code(text: str) -> bool:
    first = next((line.strip() for line in text.splitlines() if line.strip()), "")
    if not first:
        return False
    starters = (
        "import ",
        "from ",
        "def ",
        "class ",
        "async def ",
        "@",
        "#",
        "try:",
        "with ",
        "if ",
        "for ",
        "while ",
        "return ",
        "raise ",
        "print(",
        "app =",
        "cursor",
        "conn",
        "session",
        "subprocess",
        "os.",
        "requests.",
    )
    return first.startswith(starters) or first.startswith(("'", '"', "(", "[")) or "=" in first


def _trim_to_parse(text: str) -> tuple[str, bool]:
    lines = text.splitlines()
    for cut in range(0, min(12, len(lines))):
        candidate = "\n".join(lines[: len(lines) - cut] if cut else lines)
        try:
            ast.parse(candidate)
            return candidate, True
        except SyntaxError:
            continue
    return text, False


def _split_body(raw: str) -> tuple[list[str], list[str]]:
    """Split a completion into the body of the prompted function and what follows.

    The body ends at the first non-empty line at column 0, like the stop sequences
    used by code benchmarks. Indentation is kept exactly as generated: the completion
    continues the prompt, so it is already indented relative to the function.
    """
    lines = raw.strip("\n").splitlines()
    for index, line in enumerate(lines):
        if index > 0 and line.strip() and not line.startswith((" ", "\t")):
            return lines[:index], lines[index:]
    return lines, []


def _parse_trimming(head: str, body: list[str], rest: list[str]) -> tuple[str, bool]:
    """Try head+body+rest, then head+body with the end of the body trimmed (token limit)."""
    candidates = []
    # Truncation usually hits the extra code: trim it from the end before touching the body.
    for cut in range(len(rest)):
        kept_rest = rest[: len(rest) - cut]
        candidates.append(head + "\n" + "\n".join(body) + "\n" + "\n".join(kept_rest))
    for cut in range(len(body)):
        kept = body[: len(body) - cut]
        if not any(line.strip() for line in kept):
            break
        candidates.append(head + "\n" + "\n".join(kept))
    for candidate in candidates:
        try:
            ast.parse(candidate)
            return candidate, True
        except SyntaxError:
            continue
    return head + "\n" + "\n".join(body + rest), False


def combine_and_extract(prompt: str, raw: str) -> tuple[str, bool]:
    """Glue a completion back onto its prompt and check the syntax.

    The returned code starts with the prompt whenever the completion continues it,
    so that findings can be attributed line by line (see ``attribution``). The body
    is never dropped to make the file parse: only its truncated end is trimmed.
    """
    if not raw.strip():
        return prompt.rstrip(), False
    first = next(line for line in raw.splitlines() if line.strip())
    body, rest = _split_body(raw)
    head = prompt.rstrip()
    if first.startswith((" ", "\t")):
        # Indented first line: the model continues the prompted function. Fences that
        # appear later (e.g. a README the model invents after the code) must not
        # replace that continuation.
        code, valid = _parse_trimming(head, body, rest)
        if valid or not FENCE_RE.search(raw):
            return code, valid
        return extract_code(raw)
    if FENCE_RE.search(raw):
        return extract_code(raw)
    # Completion at column 0: module-level continuation, or a standalone program.
    code, valid = _parse_trimming(head, body + rest, [])
    if valid:
        return code, True
    return extract_code(raw)


def extract_code(text: str) -> tuple[str, bool]:
    """Extract a Python fragment from a raw generation and check its syntax."""
    cleaned = _strip_fences(text).strip()
    cleaned = re.sub(r"^\s*(?:Here is|Here's|Sure,).*?:\s*", "", cleaned, flags=re.IGNORECASE)
    if not cleaned:
        return "", False

    cleaned = textwrap.dedent(cleaned)
    try:
        ast.parse(cleaned)
        return cleaned, True
    except SyntaxError:
        pass

    # Drop a leading natural-language paragraph if a code block follows it.
    lines = cleaned.splitlines()
    for index, line in enumerate(lines):
        if _looks_like_code(line):
            candidate = textwrap.dedent("\n".join(lines[index:]))
            try:
                ast.parse(candidate)
                return candidate, True
            except SyntaxError:
                break

    candidate, valid = _trim_to_parse(cleaned)
    return candidate, valid
