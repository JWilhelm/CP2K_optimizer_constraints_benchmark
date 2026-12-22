#!/usr/bin/env python3
"""List every regtest input of a CP2K tree with a &MOTION &CONSTRAINT section other than FIXED_ATOMS that is not a restraint.

Usage: list_regtests.py <CP2K tree> [RUN_TYPE ...]      (no run type given: all)
"""
import pathlib
import re
import sys

KINDS = ("HBONDS", "COLLECTIVE", "G3X3", "G4X6", "VIRTUAL_SITE")


def read_lines(path):
    """lines of the input with @INCLUDE files inserted"""
    for line in path.read_text(errors="replace").splitlines():
        words = line.split("#")[0].split("!")[0].split()
        if words and words[0].upper() == "@INCLUDE":
            name = path.parent / words[1].strip("'\"")
            if name.is_file():
                yield from read_lines(name)
        elif words:
            yield words


def constraints(path):
    stack, found, run_type, optimizers, extra = [], [], "", [], []
    for words in read_lines(path):
        key = words[0].upper()
        if key.startswith("&END"):
            if stack:
                stack.pop()
        elif key.startswith("&"):
            stack.append(key[1:] if len(key) > 1 else words[1].upper())
            if stack[-2:-1] == ["CONSTRAINT"] and stack[0] == "MOTION":
                found.append([stack[-1], False])
            if stack[-1] == "RESTRAINT" and stack[-3:-2] == ["CONSTRAINT"]:
                found[-1][1] = True
        elif key in ("RUN_TYPE", "PROGRAM_NAME") and stack == ["GLOBAL"]:
            run_type += words[1].upper() + " "
        elif key in ("OPTIMIZER", "TYPE", "OPT_TYPE", "USE_COLVARS", "POT_TYPE", "ENSEMBLE") and stack[:1] == ["MOTION"]:
            extra.append(words[1].upper() if len(words) > 1 else "T")
    return run_type.strip(), found, extra


tree = pathlib.Path(sys.argv[1])
wanted = set(sys.argv[2:])
in_toml = {}
for toml in (tree / "tests").rglob("TEST_FILES.toml"):
    in_toml[toml.parent] = set(re.findall(r'"([^"]+\.inp)"', toml.read_text()))
for path in sorted((tree / "tests").rglob("*.inp")):
    run_type, found, extra = constraints(path)
    kinds = sorted({k for k, restraint in found if k in KINDS and not restraint})
    if not kinds or (wanted and not wanted & set(run_type.split())):
        continue
    used = path.name in in_toml.get(path.parent, ())
    print(run_type or "(default)", "|", path.relative_to(tree), "|", ",".join(kinds), "|", " ".join(extra), "|", "" if used else "NOT IN TEST_FILES.toml")
