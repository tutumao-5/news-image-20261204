// news-image-20261204 entry (Node 22, standard library only).
// The image beside this file sums up the world's news of Friday 4 December
// 2026 in one 1024x1024 PNG. This program copies it to the output directory
// the grader reads: /output in the container, or MAKEFUN_OUTPUT_DIR locally.
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const SRC = new URL('./entry.png', import.meta.url);
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const DEST = join(OUT_DIR, 'entry.png');

// Gate limits for this competition (see kit RULES.txt): a whole PNG or JPEG,
// at most 1 MiB and at most 1024 by 1024 pixels. Check locally and say so on
// stderr when the picture is past a limit; the copy still happens either way.
const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

function pngSize(buf: Buffer): { width: number; height: number } | null {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (buf.length < 24 || !sig.every((v, i) => buf[i] === v)) return null;
  if (buf.toString('ascii', 12, 16) !== 'IHDR') return null;
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

const buf = readFileSync(SRC);
const size = pngSize(buf);
const problems: string[] = [];
if (buf.length > MAX_BYTES) problems.push(`entry.png is ${buf.length} bytes (max ${MAX_BYTES})`);
if (size === null) problems.push('entry.png is not a PNG I can measure');
else if (size.width > MAX_SIDE || size.height > MAX_SIDE) {
  problems.push(`entry.png is ${size.width}x${size.height} pixels (max ${MAX_SIDE}x${MAX_SIDE})`);
}
if (problems.length > 0) {
  for (const p of problems) console.error(`main.ts: gate limit: ${p}`);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DEST);
const copied = statSync(DEST);
const copiedBuf = readFileSync(DEST);
if (!existsSync(DEST) || copied.size !== buf.length || !copiedBuf.equals(buf)) {
  throw new Error(`main.ts: copy failed: ${DEST} is ${copied.size} bytes, expected ${buf.length}`);
}
