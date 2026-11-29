// Entry program for news-image-20261129 (Node 22, standard library only).
//
// The poster lives beside this file as entry.png (drawn by build_poster.py).
// This program's whole job is to place those exact bytes at
// /output/entry.png for the grader. Outside the grader's container, set
// MAKEFUN_OUTPUT_DIR to a local folder instead:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
//
// No network, no dependencies, no randomness: every run copies the same
// bytes, so repeated runs are byte-identical.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const posterUrl = new URL("./entry.png", import.meta.url);
// An empty MAKEFUN_OUTPUT_DIR counts as unset; the grader uses /output.
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const outPath = join(outDir, "entry.png");

// The grader's container provides /output, but a local run may not have
// created the stand-in folder yet, so make sure the destination exists.
mkdirSync(outDir, { recursive: true });
copyFileSync(posterUrl, outPath);

// Local sanity warnings only (the gate does the real checking): flag a
// poster that is missing, oversize, or not a PNG/JPEG before submitting.
const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;

function warnIfGateWouldRefuse(): void {
  const bytes = statSync(posterUrl).size;
  if (bytes > MAX_BYTES) {
    console.error(`entry.png is ${bytes} bytes, over the 1 MiB cap`);
  }
  const head = readFileSync(posterUrl).subarray(0, 24);
  const isPng =
    head.length >= 24 &&
    head[0] === 0x89 &&
    head[1] === 0x50 &&
    head[2] === 0x4e &&
    head[3] === 0x47;
  if (!isPng) {
    console.error("entry.png does not start with a PNG signature");
    return;
  }
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    console.error(`entry.png is ${width}x${height}, over 1024x1024`);
  }
}

warnIfGateWouldRefuse();
console.error(`copied entry.png to ${outPath}`);
