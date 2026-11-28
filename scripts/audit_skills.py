from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


COPY_SUFFIX = re.compile(r"(?i)(?:[ _-](?:copy|duplicate)|\(\d+\)|\s+\d+)$")


def load_manifest(root: Path) -> dict:
    path = root / "skills-manifest.json"
    if not path.is_file():
        raise ValueError("Missing skills-manifest.json")
    return json.loads(path.read_text(encoding="utf-8"))


_FOLDED_SCALARS = {">", ">-", ">+", "|", "|-", "|+"}
_EMPTY_SCALARS = {"", "''", '""', "~", "null", "Null", "NULL"}


def frontmatter_block(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise ValueError(f"{path}: missing YAML frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError(f"{path}: incomplete YAML frontmatter")
    return parts[1]


def frontmatter_name(path: Path) -> str:
    match = re.search(r"(?m)^name:\s*['\"]?([^'\"\r\n]+)", frontmatter_block(path))
    if not match:
        raise ValueError(f"{path}: frontmatter is missing name")
    return match.group(1).strip()


def frontmatter_description(path: Path) -> str | None:
    """Return the description scalar, or None when the key is absent."""
    lines = frontmatter_block(path).splitlines()
    for index, line in enumerate(lines):
        match = re.match(r"^description:\s*(.*)$", line)
        if not match:
            continue
        rest = match.group(1).strip()
        if rest in _FOLDED_SCALARS:
            chunks: list[str] = []
            for follow in lines[index + 1 :]:
                if follow.strip() == "":
                    chunks.append("")
                    continue
                if follow[:1] in {" ", "\t"}:
                    chunks.append(follow.strip())
                    continue
                break
            while chunks and chunks[-1] == "":
                chunks.pop()
            if rest.startswith("|"):
                return "\n".join(chunks).strip()
            paragraphs: list[str] = []
            current: list[str] = []
            for chunk in chunks:
                if chunk == "":
                    if current:
                        paragraphs.append(" ".join(current))
                        current = []
                else:
                    current.append(chunk)
            if current:
                paragraphs.append(" ".join(current))
            return "\n".join(paragraphs).strip()
        if rest in _EMPTY_SCALARS:
            return ""
        if len(rest) >= 2 and rest[0] == rest[-1] and rest[0] in {"'", '"'}:
            return rest[1:-1].strip()
        return rest
    return None


def normalized_bytes(path: Path) -> bytes:
    data = path.read_bytes()
    try:
        return data.decode("utf-8").replace("\r\n", "\n").encode("utf-8")
    except UnicodeDecodeError:
        return data


def tree_files(root: Path) -> dict[str, bytes]:
    return {
        path.relative_to(root).as_posix(): normalized_bytes(path)
        for path in root.rglob("*")
        if path.is_file()
    }


def check_frontmatter(skill_file: Path, folder: Path, root: Path, errors: list[str]) -> str | None:
    try:
        declared = frontmatter_name(skill_file)
    except ValueError as exc:
        errors.append(str(exc))
        return None
    if folder.name != declared:
        errors.append(
            f"Folder/frontmatter mismatch: {folder.relative_to(root)} declares {declared!r}"
        )
    return declared


def collect_grokbot_skills(root: Path, errors: list[str]) -> set[Path]:
    """Grok Bot skills live under grokbot/<name>/ and are not in skills-manifest.json."""
    grokbot = root / "grokbot"
    found: set[Path] = set()
    if not grokbot.is_dir():
        return found

    for skill_file in sorted(grokbot.rglob("SKILL.md")):
        if not skill_file.is_file():
            continue
        folder = skill_file.parent
        relative = skill_file.relative_to(root)
        if folder.parent != grokbot:
            errors.append(
                f"Grok Bot skill must be grokbot/<name>/SKILL.md: {relative.as_posix()}"
            )
        if COPY_SUFFIX.search(folder.name):
            errors.append(f"Suspicious copy-suffixed folder: {relative.parent.as_posix()}")
        check_frontmatter(skill_file, folder, root, errors)
        try:
            description = frontmatter_description(skill_file)
        except ValueError:
            description = None
        else:
            if description is None or not description.strip():
                errors.append(
                    f"{relative.as_posix()}: frontmatter is missing a non-empty description"
                )
        found.add(skill_file.resolve())
    return found


def check_public_portability(folder: Path, skill_file: Path, root: Path, errors: list[str]) -> None:
    required_portable_files = (
        folder / "references" / "personalization.md",
        folder / "assets" / "user-profile-template.md",
    )
    for required_file in required_portable_files:
        if not required_file.is_file():
            errors.append(
                f"Public skill is missing portability file: "
                f"{required_file.relative_to(root)}"
            )

    skill_text = skill_file.read_text(encoding="utf-8")
    if "## Host compatibility" not in skill_text:
        errors.append(
            f"Public skill is missing host compatibility guidance: "
            f"{skill_file.relative_to(root)}"
        )
    if "references/personalization.md" not in skill_text:
        errors.append(
            f"Public skill does not route to its personalization guide: "
            f"{skill_file.relative_to(root)}"
        )


def validate_repository(root: Path) -> tuple[list[str], dict, int]:
    errors: list[str] = []
    manifest = load_manifest(root)
    entries = manifest.get("skills", [])
    names = [item["name"] for item in entries]
    expected = {(item["visibility"], item["name"]) for item in entries}

    if len(names) != len(set(names)):
        errors.append("skills-manifest.json contains a duplicate skill entry")
    if len(expected) != len(entries):
        errors.append("skills-manifest.json contains a duplicate visibility/name pair")

    registered_skill_files: set[Path] = set()
    seen_locations: dict[tuple[str, str], Path] = {}

    for item in entries:
        visibility = item["visibility"]
        name = item["name"]
        folder = root / "skills" / visibility / name
        skill_file = folder / "SKILL.md"

        if COPY_SUFFIX.search(name):
            errors.append(f"Suspicious copy suffix in manifest name: {name}")
        if not skill_file.is_file():
            errors.append(f"Missing canonical skill: skills/{visibility}/{name}/SKILL.md")
            continue

        registered_skill_files.add(skill_file.resolve())
        declared = check_frontmatter(skill_file, folder, root, errors)
        if declared:
            seen_locations[(visibility, declared)] = skill_file

        if visibility == "public":
            check_public_portability(folder, skill_file, root, errors)
            companion = root / "skills" / "private" / name
            companion_skill = companion / "SKILL.md"
            if companion_skill.is_file():
                registered_skill_files.add(companion_skill.resolve())
                check_frontmatter(companion_skill, companion, root, errors)
        else:
            public_copy = root / "skills" / "public" / name
            if (public_copy / "SKILL.md").is_file():
                errors.append(
                    f"Private-only skill must not have a public folder: "
                    f"skills/public/{name}"
                )

    grokbot_skills = collect_grokbot_skills(root, errors)
    registered_skill_files.update(grokbot_skills)

    actual_skill_files = {
        path.resolve()
        for path in root.rglob("SKILL.md")
        if ".git" not in path.parts
    }
    for unexpected in sorted(actual_skill_files - registered_skill_files):
        errors.append(f"Unregistered skill file: {unexpected.relative_to(root)}")

    for folder in (root / "skills").glob("*/*"):
        if folder.is_dir() and COPY_SUFFIX.search(folder.name):
            errors.append(f"Suspicious copy-suffixed folder: {folder.relative_to(root)}")

    archives = [
        path.relative_to(root)
        for path in root.rglob("*.zip")
        if ".git" not in path.parts
    ]
    for archive in sorted(archives):
        errors.append(f"Committed ZIP archive duplicates source files: {archive}")

    return errors, manifest, len(grokbot_skills)


def compare_mirror(root: Path, mirror: Path, manifest: dict) -> list[str]:
    errors: list[str] = []
    for item in manifest["skills"]:
        if item["visibility"] != "public":
            continue
        relative = Path("skills") / "public" / item["name"]
        source = root / relative
        target = mirror / relative
        if not target.is_dir():
            errors.append(f"Mirror is missing {relative.as_posix()}")
            continue

        source_files = tree_files(source)
        target_files = tree_files(target)
        for missing in sorted(source_files.keys() - target_files.keys()):
            errors.append(f"Mirror file missing: {(relative / missing).as_posix()}")
        for extra in sorted(target_files.keys() - source_files.keys()):
            errors.append(f"Mirror has extra file: {(relative / extra).as_posix()}")
        for shared in sorted(source_files.keys() & target_files.keys()):
            if source_files[shared] != target_files[shared]:
                errors.append(f"Mirror file differs: {(relative / shared).as_posix()}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit canonical AI skill folders.")
    parser.add_argument("--mirror", type=Path, help="Optional distribution mirror to compare")
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    errors, manifest, grokbot_count = validate_repository(root)
    if args.mirror:
        mirror = args.mirror.resolve()
        if not mirror.is_dir():
            errors.append(f"Mirror directory does not exist: {mirror}")
        else:
            errors.extend(compare_mirror(root, mirror, manifest))

    if errors:
        print("Skill audit failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    canonical_count = len(manifest["skills"])
    print(
        f"Skill audit passed for {canonical_count} canonical + {grokbot_count} Grok Bot skills."
    )
    if args.mirror:
        print(f"Mirror matches: {args.mirror.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
