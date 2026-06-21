#!/usr/bin/env python3
"""Storekeeper audit logger — writes ONE deterministic receipt line per run.

This is real code, not a model promise: it appends a structured, timestamped
line to storekeeper-audit.log so you have an actual record of what each run did.

Usage:
  python3 scripts/log_run.py --in 12 --ready 10 --held 2 --held-reason money --quality 1.8

Writes, e.g.:
  2026-06-21T14:03Z | review-responder | in=12 | out=12 (10 ready, 2 HELD: money) | quality=1.8/2 | nothing sent
"""
import argparse
import datetime
import os


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--skill", default="review-responder")
    p.add_argument("--in", dest="n_in", type=int, required=True, help="inputs processed")
    p.add_argument("--ready", type=int, required=True, help="drafts ready to approve")
    p.add_argument("--held", type=int, default=0, help="drafts held for human")
    p.add_argument("--held-reason", default="", help="why held, e.g. money")
    p.add_argument("--quality", type=float, default=None, help="mean quality 0-2")
    p.add_argument("--sent", action="store_true", help="set ONLY if something was actually sent")
    p.add_argument("--logfile", default="storekeeper-audit.log")
    a = p.parse_args()

    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    out_total = a.ready + a.held
    held_str = f", {a.held} HELD: {a.held_reason or 'review'}" if a.held else ""
    quality_str = f" | quality={a.quality}/2" if a.quality is not None else ""
    sent_str = "something SENT — review" if a.sent else "nothing sent"
    line = (
        f"{ts} | {a.skill} | in={a.n_in} | "
        f"out={out_total} ({a.ready} ready{held_str}){quality_str} | {sent_str}"
    )

    with open(a.logfile, "a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
