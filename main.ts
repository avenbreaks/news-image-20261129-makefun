// Entry point for the 29 November 2026 news-image entry (Node 22, stdlib only).
//
// The front page itself is drawn by build_image.py and saved next to this
// file as entry.png. This program's only job is to place that exact file at
// /output/entry.png, where the grader looks for it, and to complain on
// stderr when the picture breaks the gate's limits (1 MiB, 1024x1024),
// so a bad image is visible locally before anything is submitted.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

const bytes = readFileSync(source);
const isPng =
  bytes.length >= 24 &&
  bytes[0] === 0x89 &&
  bytes[1] === 0x50 &&
  bytes[2] === 0x4e &&
  bytes[3] === 0x47;
if (!isPng) {
  throw new Error("entry.png is not a PNG file");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (bytes.length > 1024 * 1024) {
  console.error(`entry.png is ${bytes.length} bytes, past the 1 MiB cap`);
}
if (width > 1024 || height > 1024) {
  console.error(`entry.png is ${width}x${height}, past the 1024x1024 cap`);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
console.log(
  `copied entry.png (${width}x${height}, ${statSync(target).size} bytes) to ${target}`,
);
