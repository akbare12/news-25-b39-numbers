#!/usr/bin/env python3
"""Entry runner for news-image-20261125, trial account b39, NUMBERS angle.

Wednesday, 25 November 2026 (RABU = WEDNESDAY). This script is stdlib-only
(os, shutil, sys): it copies the pre-rendered entry.png that ships in this
repository into the grader output directory. It renders nothing and imports
no third-party package, so it runs clean on the stdlib-only grader image.

The image is a numbers-led front page, 1024x640, 50 stories, 10 regions:
hero 1 is the Trump tariff wave (20% on China, 14 partners), hero 2 is the
AI chip selloff (Kospi -6.16% to 4,697.51; Samsung -9.87%; SK Hynix -11.05%),
hero 3 is Shenzhou-24 carrying the first foreign astronaut to Tiangong
(Pakistan's Muhammad Zeeshan Ali). The grid carries stories 04-50:

04 US Fed minutes signal a December rate cut is still on the table
05 US Thanksgiving travel set to break records at crowded US airports
06 US Supreme Court weighs limits on presidential tariff powers
07 CA Bank of Canada holds rate at 2.25% as inflation keeps cooling
08 MX Mexico unveils $12bn plan to lure factories nearer the US
09 EU EU leaders weigh a $90bn loan package to keep Ukraine funded
10 UK Bank of England holds rates at 4.00% in a split 5-4 vote
11 DE Germany starts rollout of its $500bn infrastructure fund
12 FR France unveils budget cuts to tame a $3.4tn national debt pile
13 PL Poland signs deal for three new offshore wind farms
14 JP Nikkei slides 3.2% as the chip rout spreads to Tokyo
15 CN China vows fresh support for private firms hit by tariffs
16 KR Foreign investors sell $2bn of Korean shares in one day
17 TW TSMC unveils its 1.4nm chip roadmap for 2027 production
18 HK Hang Seng drops 2.8% tracking the regional chip selloff
19 ID Bogor gold mine collapse kills 9 and traps 17 underground
20 ID Jakarta unveils $8bn rail link plan for the new capital
21 SG Singapore core inflation eases to 0.9% in October
22 VN Vietnam exports jump 18% on strong electronics demand
23 TH Thailand cuts rates to 1.25% to lift a slowing economy
24 IN India's economy grows 8.2% on strong festive consumption
25 PK Pakistan hails its astronaut pick for the Tiangong mission
26 BD Bangladesh garment exports rebound 12% in October
27 LK Sri Lanka reserves hit $6bn as tourism keeps recovering
28 AE UAE launches a $10bn AI fund for Gulf startups
29 QA Qatar signs a 27-year LNG supply deal with Asian buyers
30 EG Egypt inflation falls to 12.5% as the pound steadies
31 IL Israel cabinet approves the 2026 budget after a long delay
32 NG Nigeria inflation eases to 24% as food prices cool
33 ZA South Africa unveils a $5bn green energy auction
34 KE Kenya launches its largest wind farm expansion yet
35 MA Morocco opens Africa's biggest solar plant to date
36 BR Brazil central bank holds the Selic rate at 15.00%
37 AR Argentina inflation slows to 28% in October
38 CL Chile copper output rises 6% as new mines open
39 CO Colombia coffee exports hit a record $4.2bn
40 AU RBA holds the cash rate at 3.60% as jobs stay strong
41 NZ New Zealand GDP grows 0.9% in the third quarter
42 FJ Fiji named host of the 2027 Pacific climate summit
43 GL Gold steadies near $4,100 as traders seek safety
44 GL Oil holds $62 as OPEC+ weighs an output freeze
45 GL OpenAI unveils a new model as the AI race heats up
46 GL COP31 draft text drops the fossil fuel phase-out line
47 GL World Cup 2026 draw set for December 5 in Washington
48 GL WHO warns flu cases are rising across the northern hemisphere
49 GL NASA sets an Artemis III moon landing window for 2028
50 GL Fusion lab reports a net energy gain in its latest test

Usage: python3 main.py (no arguments). Output: entry.png inside the
directory named by MAKEFUN_OUTPUT_DIR, or ./out when that variable is unset.
"""
import os
import shutil
import sys

ENTRY_NAME = "entry.png"
MAX_BYTES = 1024 * 1024


def _source_path():
    """Absolute path of the entry.png shipped next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ENTRY_NAME)


def _output_dir():
    """Grader output directory, defaulting to ./out when unset or empty."""
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    return os.path.abspath(out)


def _check_source(src):
    """Fail loudly if the shipped image is missing or over the size cap."""
    if not os.path.isfile(src):
        sys.stderr.write("missing shipped image: %s\n" % src)
        return 1
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        sys.stderr.write("shipped image too large: %d bytes (cap %d)\n" % (size, MAX_BYTES))
        return 1
    with open(src, "rb") as f:
        magic = f.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        sys.stderr.write("shipped image is not a PNG file\n")
        return 1
    return 0


def _copy_and_verify(src, dst):
    """Copy the image, then confirm the copy is byte-identical to the source."""
    shutil.copyfile(src, dst)
    src_size = os.path.getsize(src)
    dst_size = os.path.getsize(dst)
    if src_size != dst_size:
        sys.stderr.write("size mismatch after copy: %d != %d\n" % (src_size, dst_size))
        return 1
    with open(src, "rb") as f_src, open(dst, "rb") as f_dst:
        while True:
            a = f_src.read(65536)
            b = f_dst.read(65536)
            if a != b:
                sys.stderr.write("byte mismatch after copy\n")
                return 1
            if not a:
                break
    return 0


def main():
    src = _source_path()
    bad = _check_source(src)
    if bad:
        return bad
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, ENTRY_NAME)
    bad = _copy_and_verify(src, dst)
    if bad:
        return bad
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
