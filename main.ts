// Entry program for the 28 November 2026 news image (Node 22, stdlib only).
// The PNG sitting next to this file is the whole entry. This program reads
// it and writes it out as entry.png in the grader's output directory, so
// every run produces the exact same bytes.
//
// Local check:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));
const target = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(target, { recursive: true });
const bytes = readFileSync(join(here, "entry.png"));
writeFileSync(join(target, "entry.png"), bytes);
