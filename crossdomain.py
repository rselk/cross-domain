#!/usr/bin/env python3
"""Cross-domain problem solving pipeline.

Takes a software problem, strips it of computing language, finds unrelated
fields that face the same dynamic, studies the most unexpected one in depth,
then maps the foreign mechanism back onto the software system and checks which
software assumptions it breaks.

Context isolation is the point of the exercise. Every stage is a separate API
call with a fresh conversation, and stages 2 and 3 are built only from the
jargon-free description. The script refuses to send them if the original
problem text or computing vocabulary leaks into their prompts.

Usage:
    python crossdomain.py problem.md
    python crossdomain.py problem.md --interactive        # choose the domain yourself
    python crossdomain.py --resume runs/<dir> --pick 3    # try another domain from the same list
    python crossdomain.py problem.md --dry-run            # print every prompt, call nothing
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROMPTS = ROOT / "prompts"
RUNS = ROOT / "runs"

MODEL = "claude-opus-5-5"
EFFORT = "high"

# Words that betray a computing or business origin. Matched case-insensitively
# on word boundaries, plurals included. Ordinary words that other fields also
# use (network, memory, node, cluster, lock, pipeline, worker, cloud, protocol)
# are left out on purpose, so a hydrologist's or immunologist's description
# can still pass. Add your own stack's names (product names, internal terms)
# with --ban.
JARGON = [
    "server", "queue", "api", "thread", "database", "db", "cache", "caching",
    "packet", "client", "throughput", "cpu", "gpu", "ram", "disk", "code",
    "codebase", "data", "dataset", "bug", "deploy", "deployment", "service",
    "microservice", "mutex", "semaphore", "transaction", "software", "hardware",
    "computer", "computing", "compute", "algorithm", "byte", "kb", "mb", "gb",
    "tb", "bandwidth", "endpoint", "http", "https", "tcp", "udp", "rpc", "sql",
    "query", "shard", "sharding", "replica", "kafka", "redis", "postgres",
    "mysql", "kubernetes", "k8s", "docker", "aws", "gcp", "azure", "app",
    "backend", "frontend", "browser", "website", "user", "customer",
    "load balancer", "qps", "rps", "sla", "slo", "timeout", "retry", "retries",
    "async", "asynchronous", "event loop", "callback", "json", "schema", "git",
    "repository", "config", "dashboard", "pubsub", "pub/sub", "llm",
    "machine learning", "revenue", "manager", "stakeholder", "cpu-bound",
    "write-ahead", "read replica", "garbage collection", "race condition",
    "deadlock", "concurrency", "parallelism", "latency",
]


def build_jargon_re(extra: list[str] = ()) -> re.Pattern:
    words = sorted({w.lower() for w in [*JARGON, *extra] if w.strip()}, key=len, reverse=True)
    return re.compile(r"\b(" + "|".join(re.escape(w) for w in words) + r")(e?s)?\b", re.IGNORECASE)


_JARGON_RE = build_jargon_re()

DOMAINS_SCHEMA = {
    "type": "object",
    "properties": {
        "candidates": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "domain": {"type": "string"},
                    "phenomenon": {"type": "string"},
                    "mechanism_hint": {"type": "string"},
                    "fit": {"type": "integer"},
                    "unexpectedness": {"type": "integer"},
                },
                "required": ["domain", "phenomenon", "mechanism_hint", "fit", "unexpectedness"],
                "additionalProperties": False,
            },
        }
    },
    "required": ["candidates"],
    "additionalProperties": False,
}


# ---------------------------------------------------------------- helpers


def find_jargon(text: str) -> list[str]:
    return sorted({m.group(1).lower() for m in _JARGON_RE.finditer(text)})


def render(template: str, **values: str) -> str:
    text = (PROMPTS / template).read_text()
    for key, value in values.items():
        text = text.replace("{" + key + "}", value)
    return text


def shingles(text: str, n: int = 6) -> set[str]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {" ".join(words[i : i + n]) for i in range(len(words) - n + 1)}


def assert_isolated(stage: str, prompt_values: dict[str, str], problem: str) -> None:
    """Refuse to send a blind stage if the software problem leaked into it."""
    leaked = shingles(problem) & shingles("\n".join(prompt_values.values()))
    # Domain names come from a blind stage and may legitimately use words like
    # "memory" or "transaction" in their own sense, so only the abstract is
    # checked for vocabulary. Every value is checked for copied phrases.
    jargon = find_jargon(prompt_values.get("abstract", ""))
    if leaked or jargon:
        detail = []
        if leaked:
            detail.append(f"phrases copied from the problem: {sorted(leaked)[:5]}")
        if jargon:
            detail.append(f"computing words: {jargon}")
        sys.exit(
            f"[{stage}] isolation check failed, not sending. " + "; ".join(detail)
            + "\nEdit 1_abstract.md in the run directory by hand and rerun with --resume."
        )


def slug(text: str, limit: int = 40) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:limit] or "run"


class Run:
    """A run directory holding every prompt and output as markdown."""

    def __init__(self, path: Path):
        self.path = path
        path.mkdir(parents=True, exist_ok=True)

    def save(self, name: str, text: str) -> None:
        (self.path / name).write_text(text)

    def load(self, name: str) -> str | None:
        p = self.path / name
        return p.read_text() if p.exists() else None


# ---------------------------------------------------------------- model calls


class Model:
    def __init__(self, dry_run: bool, model: str, effort: str):
        self.dry_run = dry_run
        self.model = model
        self.effort = effort
        if not dry_run:
            import anthropic

            self.client = anthropic.Anthropic()

    def ask(self, messages: list[dict], label: str, schema: dict | None = None):
        """One request. Returns (text, assistant_content_for_history)."""
        if self.dry_run:
            print(f"\n{'=' * 30} {label}: prompt {'=' * 30}\n{messages[-1]['content']}")
            if schema:
                fake = {"candidates": [{
                    "domain": f"Example field {i}", "phenomenon": "example phenomenon",
                    "mechanism_hint": "example", "fit": 7, "unexpectedness": 10 - i,
                } for i in range(3)]}
                return json.dumps(fake), "(dry run)"
            return f"(dry run output of {label})", f"(dry run output of {label})"

        print(f"  {label}: thinking with {self.model} ({self.effort} effort)...", flush=True)
        output_config: dict = {"effort": self.effort}
        if schema:
            output_config["format"] = {"type": "json_schema", "schema": schema}
        with self.client.beta.messages.stream(
            model=self.model,
            max_tokens=64000,
            thinking={"type": "adaptive"},
            output_config=output_config,
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
            messages=messages,
        ) as stream:
            final = stream.get_final_message()
        if final.stop_reason == "refusal":
            sys.exit(f"[{label}] the model declined: {final.stop_details}")
        if final.stop_reason == "max_tokens":
            print(f"  warning: {label} hit the output limit and may be cut off", file=sys.stderr)
        text = "".join(b.text for b in final.content if b.type == "text").strip()
        return text, final.content


def fresh(model: Model, prompt: str, label: str, schema: dict | None = None) -> str:
    """A brand-new conversation with a single user turn."""
    text, _ = model.ask([{"role": "user", "content": prompt}], label, schema)
    return text


# ---------------------------------------------------------------- stages


def stage1_abstract(model: Model, run: Run, problem: str, max_attempts: int) -> str:
    prompt = render("1_abstract.md", problem=problem)
    for attempt in range(1, max_attempts + 1):
        run.save("1_abstract.prompt.md", prompt)
        abstract = fresh(model, prompt, f"1 abstract (attempt {attempt})")
        hits = [] if model.dry_run else find_jargon(abstract)
        if not hits:
            run.save("1_abstract.md", abstract)
            return abstract
        print(f"  computing words found: {', '.join(hits)}. Rewriting.")
        prompt = (
            render("1_abstract.md", problem=problem)
            + "\n\n## A previous attempt leaked computing language\n\n"
            + f"It used these words, which are not allowed: {', '.join(hits)}.\n"
            + "Rewrite the description so none of them (or synonyms that betray a "
            + "computing origin) appear.\n\n<previous_attempt>\n"
            + abstract
            + "\n</previous_attempt>"
        )
    run.save("1_abstract.rejected.md", abstract)
    sys.exit(
        "Could not produce a jargon-free description. The last attempt is in "
        f"{run.path / '1_abstract.rejected.md'}. Edit it by hand, save it as "
        f"1_abstract.md, and rerun with --resume {run.path}"
    )


def stage2_domains(model: Model, run: Run, abstract: str, problem: str) -> list[dict]:
    assert_isolated("2 domains", {"abstract": abstract}, problem)
    prompt = render("2_domains.md", abstract=abstract)
    run.save("2_domains.prompt.md", prompt)
    raw = fresh(model, prompt, "2 domains", schema=DOMAINS_SCHEMA)
    candidates = json.loads(raw)["candidates"]
    candidates.sort(key=lambda c: (-c["unexpectedness"], -c["fit"]))
    run.save("2_domains.json", json.dumps(candidates, indent=2))
    lines = ["# Candidate domains (most unexpected first)\n"]
    for i, c in enumerate(candidates, 1):
        lines.append(
            f"{i}. **{c['domain']}** (unexpectedness {c['unexpectedness']}, fit {c['fit']})\n"
            f"   - {c['phenomenon']}\n   - {c['mechanism_hint']}\n"
        )
    run.save("2_domains.md", "\n".join(lines))
    return candidates


def choose_domain(candidates: list[dict], pick: int | None, interactive: bool, min_fit: int) -> dict:
    if pick:
        return candidates[pick - 1]
    if interactive:
        print("\nCandidate domains, most unexpected first:\n")
        for i, c in enumerate(candidates, 1):
            print(f"  {i:2}. {c['domain']}  [unexpected {c['unexpectedness']}, fit {c['fit']}]")
            print(f"      {c['phenomenon']}")
        while True:
            choice = input("\nPick a number (Enter for 1): ").strip() or "1"
            if choice.isdigit() and 1 <= int(choice) <= len(candidates):
                return candidates[int(choice) - 1]
    # Most unexpected domain that still fits the dynamic well enough to be worth studying.
    good = [c for c in candidates if c["fit"] >= min_fit]
    return (good or candidates)[0]


def stage3_deep_dive(model: Model, run: Run, abstract: str, problem: str, choice: dict) -> str:
    values = {"domain": choice["domain"], "phenomenon": choice["phenomenon"], "abstract": abstract}
    assert_isolated("3 deep dive", values, problem)
    prompt = render("3_deep_dive.md", **values)
    run.save("3_deep_dive.prompt.md", prompt)
    deep = fresh(model, prompt, f"3 deep dive: {choice['domain']}")
    run.save("3_deep_dive.md", deep)
    return deep


def stage4_5_map_back(model: Model, run: Run, problem: str, abstract: str, choice: dict, deep: str) -> None:
    prompt4 = render(
        "4_map_back.md", problem=problem, abstract=abstract, domain=choice["domain"], deep_dive=deep
    )
    run.save("4_map_back.prompt.md", prompt4)
    messages = [{"role": "user", "content": prompt4}]
    mapped, content = model.ask(messages, "4 map back")
    run.save("4_map_back.md", mapped)

    # Stage 5 continues the same conversation, so it can judge the design it just made.
    prompt5 = render("5_assumptions.md")
    run.save("5_assumptions.prompt.md", prompt5)
    messages += [{"role": "assistant", "content": content}, {"role": "user", "content": prompt5}]
    verdict, _ = model.ask(messages, "5 assumptions")
    run.save("5_assumptions.md", verdict)


def write_report(run: Run, root: Run, choice: dict) -> Path:
    parts = [
        f"# Cross-domain report: {choice['domain']}\n",
        "## 1. The problem without computing terms\n", root.load("1_abstract.md") or "",
        "\n## 2. Candidate domains\n", root.load("2_domains.md") or "",
        f"\n## 3. How {choice['domain']} handles it\n", run.load("3_deep_dive.md") or "",
        "\n## 4. Mapped back onto the software\n", run.load("4_map_back.md") or "",
        "\n## 5. Assumptions it breaks\n", run.load("5_assumptions.md") or "",
    ]
    run.save("REPORT.md", "\n".join(parts))
    return run.path / "REPORT.md"


# ---------------------------------------------------------------- main


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("problem", nargs="?", help="file with the software problem ('-' for stdin)")
    ap.add_argument("--resume", type=Path, help="reuse stages 1-2 from an earlier run directory")
    ap.add_argument("--pick", type=int, help="use candidate N from the domain list (1 = most unexpected)")
    ap.add_argument("--domain", help="skip the list and study this field instead")
    ap.add_argument("--interactive", action="store_true", help="choose the domain at the prompt")
    ap.add_argument("--min-fit", type=int, default=6, help="auto-pick ignores domains with fit below this (default 6)")
    ap.add_argument("--ban", action="append", default=[], metavar="WORD",
                    help="extra word to keep out of the abstract, e.g. your product or system names (repeatable)")
    ap.add_argument("--attempts", type=int, default=3, help="rewrites allowed to remove jargon in stage 1")
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--effort", default=EFFORT, choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--dry-run", action="store_true", help="print prompts instead of calling the model")
    ap.add_argument("--check", type=Path, metavar="FILE",
                    help="only scan FILE for computing words (exit 1 if any) and stop")
    args = ap.parse_args()
    global _JARGON_RE
    _JARGON_RE = build_jargon_re([w for item in args.ban for w in item.split(",")])

    if args.check:
        hits = find_jargon(args.check.read_text())
        print("clean" if not hits else "computing words found: " + ", ".join(hits))
        sys.exit(1 if hits else 0)

    if args.resume:
        root = Run(args.resume)
        problem = root.load("problem.md")
        if problem is None:
            sys.exit(f"{args.resume} has no problem.md")
    else:
        if not args.problem:
            ap.error("give a problem file, or --resume a run")
        problem = sys.stdin.read() if args.problem == "-" else Path(args.problem).read_text()
        stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
        prefix = "dryrun-" if args.dry_run else ""
        root = Run(RUNS / f"{prefix}{stamp}-{slug(problem.splitlines()[0] if problem.strip() else 'run')}")
        root.save("problem.md", problem)
    problem = problem.strip()

    model = Model(args.dry_run, args.model, args.effort)
    print(f"Run directory: {root.path}")

    abstract = root.load("1_abstract.md") or stage1_abstract(model, root, problem, args.attempts)
    print("\n--- Jargon-free description ---\n" + abstract + "\n")

    if args.domain:
        choice = {"domain": args.domain, "phenomenon": "the place in this field where the dynamic below appears",
                  "fit": 0, "unexpectedness": 0}
        if not root.load("2_domains.md"):
            root.save("2_domains.md", f"(skipped: domain chosen by hand: {args.domain})")
    else:
        cached = root.load("2_domains.json")
        candidates = json.loads(cached) if cached else stage2_domains(model, root, abstract, problem)
        choice = choose_domain(candidates, args.pick, args.interactive, args.min_fit)
    print(f"Studying: {choice['domain']}")

    run = Run(root.path / "domains" / slug(choice["domain"]))
    run.save("choice.json", json.dumps(choice, indent=2))
    deep = stage3_deep_dive(model, run, abstract, problem, choice)
    stage4_5_map_back(model, run, problem, abstract, choice, deep)
    report = write_report(run, root, choice)
    print(f"\nDone. Full report: {report}")


if __name__ == "__main__":
    main()
