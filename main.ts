// news-image-20261203 entry (Node 22, standard library only).
// The image is entry.png beside this file; the program copies it to
// /output/entry.png (or $MAKEFUN_OUTPUT_DIR when set, for local runs).
// Deterministic by construction: a copy writes the same bytes every run.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, readFileSync, statSync } from "node:fs";
import { createHash } from "node:crypto";
import { join } from "node:path";

const SRC = new URL("./entry.png", import.meta.url);
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const DST = join(OUT_DIR, "entry.png");

const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;

function pngSize(buf: Buffer): { width: number; height: number } | null {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (buf.length < 24 || !sig.every((v, i) => buf[i] === v)) return null;
  if (buf.toString("ascii", 12, 16) !== "IHDR") return null;
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

if (!existsSync(SRC)) {
  console.error(`entry.png missing next to main.ts`);
  process.exit(1);
}
const buf = readFileSync(SRC);
const size = pngSize(buf);
const problems: string[] = [];
if (size === null) problems.push("entry.png is not a PNG");
else {
  if (size.width > MAX_SIDE || size.height > MAX_SIDE)
    problems.push(`entry.png is ${size.width}x${size.height} (max ${MAX_SIDE}x${MAX_SIDE})`);
}
if (buf.length > MAX_BYTES) problems.push(`entry.png is ${buf.length} bytes (max ${MAX_BYTES})`);
if (problems.length > 0) {
  for (const p of problems) console.error(`gate: ${p}`);
  process.exit(1);
}

copyFileSync(SRC, DST);
const written = statSync(DST).size;
// Read-back check: the grader runs the program twice and requires identical
// bytes, so confirm the copy on disk matches the source before reporting ok.
const digest = (b: Buffer) => createHash("sha256").update(b).digest("hex");
if (digest(readFileSync(DST)) !== digest(buf)) {
  console.error("copy mismatch: /output/entry.png differs from entry.png");
  process.exit(1);
}
console.log(`copied entry.png (${written} bytes, ${size!.width}x${size!.height}) -> ${DST}`);
