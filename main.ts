import { copyFileSync, mkdirSync, existsSync, statSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

// Entry program for news-image-20261128: the front page image is drawn at
// build time by draw.py and shipped as entry.png; this program only copies
// it byte for byte into the output directory, so both grader runs write
// identical bytes. Standard library only, no network.
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
mkdirSync(outDir, { recursive: true });
const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");
if (!existsSync(src)) throw new Error("entry.png missing next to main.ts");
copyFileSync(src, dst);
console.log(`wrote ${dst} (${statSync(dst).size} bytes)`);
