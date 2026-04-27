#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

function usage(exitCode = 0) {
  const msg = `
Usage:
  npx github:powerfedora/InsHealthunderwriting [--dir <path>] [--force]

Options:
  --dir     Target directory to install into.
            Default: .agents/skills/InsHealthunderwriting (relative to current directory)
  --force   Overwrite target directory if it exists.
  -h,--help Show help.
`.trim();
  process.stdout.write(msg + "\n");
  process.exit(exitCode);
}

function parseArgs(argv) {
  const out = { dir: null, force: false };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "-h" || a === "--help") usage(0);
    if (a === "--force") {
      out.force = true;
      continue;
    }
    if (a === "--dir") {
      const v = argv[i + 1];
      if (!v) {
        process.stderr.write("Missing value for --dir\n");
        usage(1);
      }
      out.dir = v;
      i++;
      continue;
    }
    process.stderr.write(`Unknown argument: ${a}\n`);
    usage(1);
  }
  return out;
}

function rmDir(p) {
  fs.rmSync(p, { recursive: true, force: true });
}

function copyDir(src, dest) {
  fs.mkdirSync(dest, { recursive: true });
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    const from = path.join(src, entry.name);
    const to = path.join(dest, entry.name);
    if (entry.isDirectory()) copyDir(from, to);
    else if (entry.isFile()) fs.copyFileSync(from, to);
  }
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  const cwd = process.cwd();
  const targetRel = args.dir || ".agents/skills/InsHealthunderwriting";
  const target = path.resolve(cwd, targetRel);

  const packageRoot = path.resolve(__dirname, "..");
  const include = [
    "SKILL.md",
    "assets",
    "references",
    "scripts",
    "README.md",
    "LICENSE"
  ];

  if (fs.existsSync(target)) {
    if (!args.force) {
      process.stderr.write(
        `Target already exists: ${target}\n` +
          "Re-run with --force to overwrite, or choose another --dir.\n"
      );
      process.exit(2);
    }
    rmDir(target);
  }

  fs.mkdirSync(target, { recursive: true });
  for (const rel of include) {
    const src = path.join(packageRoot, rel);
    const dest = path.join(target, rel);
    if (!fs.existsSync(src)) continue;
    const st = fs.statSync(src);
    if (st.isDirectory()) copyDir(src, dest);
    else if (st.isFile()) fs.copyFileSync(src, dest);
  }

  process.stdout.write(
    `Installed InsHealthunderwriting skill to:\n  ${target}\n\n` +
      "Next:\n" +
      `  python "${path.join(target, "scripts/generate_health_questionnaire_report.py")}" --input "${path.join(
        target,
        "assets/health-intake-example.json"
      )}" --format json\n`
  );
}

main();

