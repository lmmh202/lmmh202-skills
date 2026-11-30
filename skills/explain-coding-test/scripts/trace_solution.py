#!/usr/bin/env python3
"""Run a Python solution on given stdin and record watched variables after each line.

Usage:
    python3 trace_solution.py solution.py --input input.txt --watch dp,i,j [--max-steps 300]

Prints JSON to stdout: {"steps": [...], "output": "...", "truncated": bool}.
Each step is {"step", "line", "code", "vars"}; "vars" is the state after that line ran.
"""
import argparse
import copy
import io
import json
import sys

MISSING = object()


def snapshot(frame, names):
    values = {}
    for name in names:
        value = frame.f_locals.get(name, frame.f_globals.get(name, MISSING))
        if value is MISSING:
            continue
        try:
            value = copy.deepcopy(value)
        except Exception:
            value = repr(value)
        values[name] = value
    return values


def to_json(value):
    if isinstance(value, (list, tuple)):
        return [to_json(v) for v in value]
    if isinstance(value, dict):
        return {str(k): to_json(v) for k, v in value.items()}
    if isinstance(value, (set, frozenset)):
        return sorted((to_json(v) for v in value), key=repr)
    if isinstance(value, (int, float, str, bool)) or value is None:
        return value
    return repr(value)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("solution")
    parser.add_argument("--input", help="file to use as stdin")
    parser.add_argument("--watch", default="", help="comma-separated variable names")
    parser.add_argument("--max-steps", type=int, default=300)
    args = parser.parse_args()

    with open(args.solution, encoding="utf-8") as f:
        source = f.read()
    lines = source.splitlines()
    names = [n.strip() for n in args.watch.split(",") if n.strip()]
    filename = "<solution>"

    steps = []
    pending = {}  # frame -> line number that is about to run
    truncated = False

    def record(frame, lineno):
        nonlocal truncated
        if len(steps) >= args.max_steps:
            truncated = True
            return
        steps.append({
            "step": len(steps) + 1,
            "line": lineno,
            "code": lines[lineno - 1].strip() if 0 < lineno <= len(lines) else "",
            "vars": to_json(snapshot(frame, names)),
        })

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != filename:
            return None
        if event in ("line", "return"):
            # The previous line in this frame has finished; record the state it left.
            prev = pending.pop(frame, None)
            if prev is not None:
                record(frame, prev)
            if event == "line":
                pending[frame] = frame.f_lineno
        return tracer

    stdin_text = ""
    if args.input:
        with open(args.input, encoding="utf-8") as f:
            stdin_text = f.read()

    real_stdin, real_stdout = sys.stdin, sys.stdout
    sys.stdin = io.StringIO(stdin_text)
    captured = io.StringIO()
    sys.stdout = captured
    code = compile(source, filename, "exec")
    error = None
    sys.settrace(tracer)
    try:
        exec(code, {"__name__": "__main__"})
    except SystemExit:
        pass
    except Exception as exc:  # report the error alongside the partial trace
        error = f"{type(exc).__name__}: {exc}"
    finally:
        sys.settrace(None)
        sys.stdin, sys.stdout = real_stdin, real_stdout

    result = {"steps": steps, "output": captured.getvalue(), "truncated": truncated}
    if error:
        result["error"] = error
    json.dump(result, sys.stdout, ensure_ascii=False, indent=1)
    print()


if __name__ == "__main__":
    main()
