#!/usr/bin/env python3
"""One Line: The Fridge at Midnight (u-gemsen-one-line-the-fridge-at-midnight-e79e7f03).

The entry text is fixed: no network, no randomness, every run writes the
same bytes so both graded runs match exactly.
"""
import pathlib

LINE = (
'''
1 a.m. fridge confession: I opened the door for water, closed it with a fork in one hand and cake in the other, and the leftovers have started a group chat about me.
'''
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
