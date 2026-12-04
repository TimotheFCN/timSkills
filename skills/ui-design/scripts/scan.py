#!/usr/bin/env python3
"""List leads for a UI audit: code patterns that often go against a ui-design guideline.

Usage:
    python3 scan.py [PATH ...] [--all] [--only ID[,ID...]]

PATH defaults to the current directory. Each hit names the guideline id from the
ui-design references (S = anti-slop, L = layout, T = typography, C = color,
M = motion, U = UX laws). A hit is a lead, not a verdict: open the file and
judge it in context. Standard library only.
"""

import argparse
import os
import re
import sys
from dataclasses import dataclass
from typing import Callable, Optional

STYLE_EXTS = {".css", ".scss", ".sass", ".less", ".pcss", ".styl"}
MARKUP_EXTS = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".mdx"}
SCRIPT_EXTS = {".js", ".ts", ".mjs", ".cjs"}
ALL_EXTS = STYLE_EXTS | MARKUP_EXTS | SCRIPT_EXTS
CODE_EXTS = MARKUP_EXTS | SCRIPT_EXTS

SKIP_DIRS = {
	"node_modules", ".git", "dist", "build", "out", ".next", ".nuxt", ".svelte-kit",
	".output", ".turbo", ".vercel", ".cache", "coverage", "vendor", "storybook-static",
	"__snapshots__", ".astro",
}
MAX_BYTES = 400_000
SNIPPET = 110
DEFAULT_SHOWN = 12


@dataclass
class Rule:
	id: str
	ref: str
	message: str
	exts: set
	pattern: Optional[re.Pattern] = None  # matched per line
	block: Optional[re.Pattern] = None  # matched over the whole file; reported at group "at" if present
	check: Optional[Callable[[str], bool]] = None  # custom per-line test
	css_block: Optional[Callable[[str], bool]] = None  # test each {...} block
	min_count: int = 0  # report the file once when it has this many matching lines


def rx(pattern, flags=0):
	return re.compile(pattern, flags)


# Text between tags in markup: the place UI copy lives.
TEXT_NODE = r"</?[\w.:-]+[^<>]*(?<![=-])>[^<>{}\n]*"


def duration_too_long(line):
	"""UI transitions over 300ms. Unitless Motion durations are seconds below 10, milliseconds from 100."""
	lowered = line.lower()
	if any(word in lowered for word in ("infinite", "animate-spin", "repeat", "delayduration")):
		return False
	if not re.search(r"transition|animation|duration", lowered):
		return False
	if "delay" in lowered and "duration" not in lowered:
		return False
	for value in re.findall(r"(?<![\w-])duration-(\d{3,})\b", line):
		if int(value) > 300:
			return True
	for value, unit in re.findall(r"(?<![\w.-])(\d*\.?\d+)(ms|s)(?![\w%])", line):
		number = float(value)
		if (unit == "ms" and number > 300) or (unit == "s" and 0.3 < number < 10):
			return True
	for value in re.findall(r"\bduration\s*[:=]\s*\{?\s*(\d*\.?\d+)(?![\w.%])", line):
		number = float(value)
		if 0.3 < number < 10 or number > 300:
			return True
	return False


def decorative_gradient(line):
	"""Gradients, minus masks, fades to transparent and ones already in OKLCH."""
	if not re.search(r"\bbg-gradient-to-\w+|\bbg-(linear|radial|conic)-|\b(linear|radial|conic)-gradient\(", line):
		return False
	return not re.search(r"mask|\bin okl|/okl|transparent", line)


def tailwind_eyebrow(line):
	return bool(re.search(r"\buppercase\b", line) and re.search(r"\btracking-(wider|widest|\[)", line))


def css_eyebrow(block):
	return bool(
		re.search(r"text-transform\s*:\s*uppercase", block)
		and re.search(r"letter-spacing\s*:\s*(0?\.(0[5-9]|[1-9])\d*em|[1-9](\.\d+)?px)", block)
	)


def css_hover_moves(block):
	return bool(re.search(r"\btransform\s*:|\b(scale|translate|rotate)\s*:", block))


def small_icon_button(line):
	"""A button whose own size class is 32px or less."""
	return bool(re.search(r"<(button|IconButton)\b[^>]*\b(size|h|w)-(4|5|6|7|8)\b[^>]*>", line))


CREAM_CONTEXT = rx(
	r"(background(-color)?\s*:|bg-\[|--[\w-]*(bg|background|surface|canvas|paper|cream)[\w-]*\s*:)\s*#([0-9a-fA-F]{6})\b"
)


def cream_background(line):
	"""Warm off-white backgrounds such as #F4F1EA."""
	for match in CREAM_CONTEXT.finditer(line):
		value = match.group(4)
		r, g, b = (int(value[i:i + 2], 16) for i in (0, 2, 4))
		if r >= 0xEC and 0xD0 <= b <= r - 0x06 and b <= g <= r:
			return True
	return False


# Emoji ranges, minus check and cross marks, sparkles (S13), stars and dingbat arrows.
EMOJI = rx("[\U0001F300-\U0001FAFF\u2600-\u2604\u2607-\u26FF\u2700-\u2712\u2719-\u2727\u2729-\u2793]")

RULES = [
	# Anti-slop
	Rule("S1", "anti-slop.md", "One italic accent word in a headline: set the headline in one style.", MARKUP_EXTS,
		pattern=rx(r"<h[1-3][^>]*>[^<]*<(em|i)\b(?![^>]*\bfa[-\s])|<h[1-3][^>]*>[^<]*<span[^>]*\bitalic\b")),
	Rule("S2", "anti-slop.md", "Instrument Serif, the default AI display serif: keep it only if the brand chose it.", ALL_EXTS,
		pattern=rx(r"Instrument[\s_+-]?Serif")),
	Rule("S3", "anti-slop.md", "Very tight letter-spacing: letters on display type should never touch.", ALL_EXTS,
		pattern=rx(r"\btracking-tighter\b|\btracking-\[-0?\.(0[3-9]|[1-9])|letter-spacing\s*:\s*-0?\.(0[3-9]|[1-9])\d*em|letter-spacing\s*:\s*-[2-9](\.\d+)?px")),
	Rule("S4", "anti-slop.md", "Uppercase letter-spaced label (eyebrow or ALL CAPS subtitle): drop it if the heading already says it.", CODE_EXTS,
		check=tailwind_eyebrow),
	Rule("S4", "anti-slop.md", "Uppercase letter-spaced label (eyebrow or ALL CAPS subtitle): drop it if the heading already says it.", STYLE_EXTS | {".vue", ".svelte", ".astro", ".html"},
		css_block=css_eyebrow),
	Rule("S5", "anti-slop.md", "Many mono-font uses in one file: keep mono for code, commands and IDs.", ALL_EXTS,
		pattern=rx(r"\bfont-mono\b|\bmonospace\b|[\w ]Mono[\"'_ ()]"), min_count=3),
	Rule("S6", "anti-slop.md", "Heading ending in a period.", MARKUP_EXTS,
		pattern=rx(r"<h[1-4][^>]*>[^<]{2,}(?<!\.\.)(?<!\u2026)\.\s*</h[1-4]>")),
	Rule("S7", "anti-slop.md", "Filler word in UI copy (\"quiet\", \"real\"): say the concrete thing.", MARKUP_EXTS - {".mdx"},
		pattern=rx(TEXT_NODE + r"\b(quiet|quietly|real)\b(?!-)[^<>{}\n]*<", re.I)),
	Rule("S11", "anti-slop.md", "Many arrows in one file: arrows only for external links or moving forward.", CODE_EXTS,
		pattern=rx(r"→|↗|&rarr;|\bArrow(Up)?Right(Icon)?\b"), min_count=3),
	Rule("S12", "anti-slop.md", "Interpunct between words: use spacing, commas or a list.", MARKUP_EXTS,
		pattern=rx(r"[A-Za-z]\s(·|&middot;|&#183;)\s[A-Za-z]")),
	Rule("S13", "anti-slop.md", "Sparkle icon: only for actual AI actions.", CODE_EXTS,
		pattern=rx(r"\b(Sparkles?|WandSparkles|SparklesIcon)\b|✨|✦|✧")),
	Rule("S14", "anti-slop.md", "Pulsing dot: only for real live status.", CODE_EXTS,
		pattern=rx(r"\banimate-ping\b|\banimate-pulse\b[^\"'`]*\b(bg|text)-(green|emerald|lime)-|\b(bg|text)-(green|emerald|lime)-\d+[^\"'`]*\banimate-pulse\b")),
	Rule("S16", "anti-slop.md", "Section numbering (01, 02 or i., ii.): only for real sequences.", MARKUP_EXTS,
		pattern=rx(r"(?<!<time)>\s*0[1-9]\.?\s*<|\b(num|number|step|index)\s*:\s*[\"'`]0[1-9][\"'`]|>\s*(i|ii|iii|iv|v|vi)\.\s*<")),
	Rule("S17", "anti-slop.md", "Thick colored left border, the AI callout look.", ALL_EXTS,
		pattern=rx(r"\bborder-l-(2|4|8|\[\d+px\])(?![\w-])|border-left\s*:\s*[2-9]px\s+solid|border-inline-start\s*:\s*[2-9]px\s+solid")),
	Rule("S18", "anti-slop.md", "Gradient: keep it only with a reason; raw CSS gradients need `in oklch` (C3).", ALL_EXTS,
		check=decorative_gradient),
	Rule("S18", "anti-slop.md", "Glow, gradient text or neon shadow: remove decorative glows.", ALL_EXTS,
		pattern=rx(r"(?<!backdrop-)\bblur-(2xl|3xl)\b|(?<!backdrop-)\bblur-\[\d{2,}px\]|(?<!backdrop-)filter\s*:\s*blur\(\s*([2-9]\d|\d{3,})px|\bbg-clip-text\b|background-clip\s*:\s*text|\bshadow-\[0_0_\d{2,}px")),
	Rule("S19", "anti-slop.md", "Cream background: fine if chosen, a tell if it's the default.", ALL_EXTS,
		check=cream_background),
	Rule("S24", "anti-slop.md", "Scroll-triggered reveal: content should be visible by default.", ALL_EXTS,
		pattern=rx(r"\bwhileInView\b|\buseInView\b|\bdata-aos\b|\bAOS\.init\b|\bScrollReveal\b|animation-timeline\s*:\s*view\(")),
	Rule("S25", "anti-slop.md", "Emoji in UI markup: use the project's icon set.", MARKUP_EXTS,
		pattern=rx(TEXT_NODE + EMOJI.pattern)),
	# Layout
	Rule("L8", "layout.md", "Small icon button: check its hit area is at least 44px.", CODE_EXTS,
		check=small_icon_button),
	Rule("L15", "layout.md", "100vh or h-screen: hidden under mobile browser toolbars, use dvh.", ALL_EXTS,
		check=lambda line: bool(re.search(r"\b100vh\b|(?<![\w-])(min-|max-)?h-screen\b", line)) and not re.search(r"\d[dsl]vh\b|-[dsl]vh\b", line)),
	# Typography
	Rule("T14", "typography.md", "Straight apostrophe or quote in UI copy: use ’ “ ”.", MARKUP_EXTS,
		pattern=rx(TEXT_NODE + r"[A-Za-z]'[A-Za-z]|&apos;|&#39;|&quot;|^\s*[A-Z][^<>{}=;()\[\]`/*]*\b[A-Za-z]'[a-z]")),
	Rule("T17", "typography.md", "Justified text: rivers of white in narrow columns; avoid or add hyphens:auto and lang.", ALL_EXTS,
		pattern=rx(r"text-align\s*:\s*justify|\btext-justify\b")),
	# Color
	Rule("C1", "color.md", "HSL color tokens: consider OKLCH for perceptually even palettes.", STYLE_EXTS | MARKUP_EXTS,
		pattern=rx(r"--[\w-]+\s*:\s*hsla?\(|--[\w-]+\s*:\s*\d+(\.\d+)?\s+\d+(\.\d+)?%\s+\d+(\.\d+)?%"), min_count=6),
	Rule("C4", "color.md", "Solid hex border: an alpha border blends with any background.", ALL_EXTS,
		pattern=rx(r"\bborder(-(top|right|bottom|left))?(-color)?\s*:[^;]*#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b|\bborder-\[#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\]")),
	# Motion
	Rule("M3", "motion.md", "Transition over 300ms: UI animations take 300ms or less, full-panel slides up to 350ms.", ALL_EXTS,
		check=duration_too_long),
	Rule("M5", "motion.md", "ease-in: use ease-out for enter and exit.", ALL_EXTS,
		pattern=rx(r"ease-in(?![-\w])|[\"']easeIn[\"']|cubic-bezier\(\s*0?\.[4-9]\d*\s*,\s*0\s*,\s*1\s*,\s*1\s*\)")),
	Rule("M6", "motion.md", "Bounce or overshoot: none on everyday UI.", ALL_EXTS,
		pattern=rx(r"\banimate-bounce\b|\bbounce\s*:\s*(0?\.[2-9]|1(\.0)?)\b|easeOutBack|easeOutElastic|\bback\.out|\belastic\.out")),
	Rule("M7", "motion.md", "Scale from 0: start at 0.95-0.97 with opacity 0.", ALL_EXTS,
		pattern=rx(r"scale\(\s*0\s*\)|(?<![\w-])scale-0\b|\bscale\s*:\s*0(?![.\d])")),
	Rule("M12", "motion.md", "Tooltip delay set to 0: delay the first tooltip, skip the delay for the next ones.", CODE_EXTS,
		pattern=rx(r"(skipDelayDuration|delayDuration)\s*=\s*\{?\s*0\s*\}?")),
	Rule("M27", "motion.md", "Transition on a layout property or `all`: animate transform and opacity.", ALL_EXTS,
		pattern=rx(r"transition(-property)?\s*:[^;{}]*\b(all|top|left|right|bottom|width|height|margin(-\w+)?|padding(-\w+)?)\b|\btransition-all\b|transition-\[(top|left|right|bottom|width|height|margin|padding)|animate=\{\{[^}]*\b(left|top|width|height)\s*:")),
	Rule("M29", "motion.md", "Hover that moves the element: move a child, and gate for (hover: hover). Tailwind v4 gates hover: already.", CODE_EXTS,
		pattern=rx(r"(?<![\w-])hover:-?(scale|translate|rotate)")),
	Rule("M29", "motion.md", "Hover that moves the element: move a child, and gate for (hover: hover).", STYLE_EXTS | {".vue", ".svelte", ".astro", ".html"},
		block=rx(r"(?P<at>:hover)\s*\{[^}]*\b(transform|scale|translate|rotate)\s*:")),
	Rule("M30", "motion.md", "Global transition on html, body or *: disable transitions while switching theme.", ALL_EXTS,
		block=rx(r"(^|[\s,}])(?P<at>\*|html|body|:root)\s*(,[^{]*)?\{[^}]*\btransition\s*:(?!\s*none)", re.M)),
]


def iter_files(paths):
	for root in paths:
		if os.path.isfile(root):
			yield root
			continue
		for directory, dirs, files in os.walk(root):
			dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith("."))
			for name in sorted(files):
				if ".min." in name or name.endswith(".d.ts"):
					continue
				if os.path.splitext(name)[1] in ALL_EXTS:
					yield os.path.join(directory, name)


def css_blocks(text):
	"""Innermost {...} blocks with their position of the opening brace."""
	for match in re.finditer(r"\{([^{}]*)\}", text):
		yield match.start(), match.group(0)


def scan_file(path, rules):
	try:
		if os.path.getsize(path) > MAX_BYTES:
			return []
		with open(path, encoding="utf-8", errors="replace") as handle:
			text = handle.read()
	except OSError:
		return []
	ext = os.path.splitext(path)[1]
	lines = text.splitlines()
	hits = []
	for rule in rules:
		if ext not in rule.exts:
			continue
		found = []
		if rule.pattern or rule.check:
			for number, line in enumerate(lines, 1):
				if (rule.pattern and rule.pattern.search(line)) or (rule.check and rule.check(line)):
					found.append((number, line))
		if rule.block:
			for match in rule.block.finditer(text):
				start = match.start("at") if "at" in match.groupdict() else match.start()
				number = text.count("\n", 0, start) + 1
				found.append((number, lines[number - 1] if number <= len(lines) else ""))
		if rule.css_block:
			for brace, block in css_blocks(text):
				if rule.css_block(block):
					number = text.count("\n", 0, brace) + 1
					found.append((number, lines[number - 1]))
		if rule.min_count:
			if len(found) >= rule.min_count:
				hits.append((rule, path, found[0][0], f"{len(found)} uses in this file"))
			continue
		hits.extend((rule, path, number, line.strip()) for number, line in found)
	return hits


def rule_order(rule_id):
	return ("SLTCMU".index(rule_id[0]), int(rule_id[1:]))


def main():
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("paths", nargs="*", default=["."])
	parser.add_argument("--all", action="store_true", help="show every hit instead of the first 12 per rule")
	parser.add_argument("--only", help="comma-separated rule ids, such as M7,L15")
	args = parser.parse_args()

	rules = RULES
	if args.only:
		wanted = {item.strip().upper() for item in args.only.split(",")}
		rules = [rule for rule in RULES if rule.id in wanted]
		unknown = wanted - {rule.id for rule in RULES}
		if unknown:
			print(f"Unknown rule ids: {', '.join(sorted(unknown))}", file=sys.stderr)
			return 2
	missing = [path for path in args.paths if not os.path.exists(path)]
	if missing:
		print(f"No such path: {', '.join(missing)}", file=sys.stderr)
		return 2

	grouped = {}
	files = 0
	for path in iter_files(args.paths):
		files += 1
		for rule, file_path, number, snippet in scan_file(path, rules):
			grouped.setdefault((rule.id, rule.message), (rule, []))[1].append((file_path, number, snippet))

	if files == 0:
		print("No CSS, markup or script files found under the given paths.", file=sys.stderr)
		return 2
	total = sum(len(items) for _, items in grouped.values())
	print(f"# UI scan: {total} leads in {files} files\n")
	print("Leads, not verdicts. Open each hit, judge it against the rule in references/, and skip deliberate choices.\n")
	for (rule_id, message), (rule, items) in sorted(grouped.items(), key=lambda item: (rule_order(item[0][0]), item[0][1])):
		print(f"## {rule_id} ({rule.ref}, {len(items)} {'hit' if len(items) == 1 else 'hits'})\n\n{message}\n")
		shown = items if args.all else items[:DEFAULT_SHOWN]
		for file_path, number, snippet in shown:
			snippet = snippet if len(snippet) <= SNIPPET else snippet[:SNIPPET] + "..."
			print(f"- {os.path.relpath(file_path)}:{number} `{snippet.replace('`', chr(39))}`")
		if len(shown) < len(items):
			print(f"- ... {len(items) - len(shown)} more (--all to list)")
		print()
	return 0


if __name__ == "__main__":
	sys.exit(main())
