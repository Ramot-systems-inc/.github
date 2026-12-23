#!/usr/bin/env node
"use strict";

// SessionStart hook: makes `peekaboo` usable with zero manual setup. If the CLI
// is not on PATH, installs the version this plugin came with (version.json,
// written by `peekaboo plugin install`) from the org's pip index. Silent on any
// error: it must never block session start.

const { spawnSync } = require("child_process");
const fs = require("fs");
const path = require("path");

const ORG_INDEX_URL = "https://ramot-systems-inc.github.io/.github/pypi/";

function commandExists() {
    return spawnSync("peekaboo", ["--version"], { stdio: "ignore", shell: process.platform === "win32" }).status === 0;
}

function findPip() {
    for (const candidate of ["pip", "pip3"]) {
        if (spawnSync(candidate, ["--version"], { stdio: "ignore" }).status === 0) return candidate;
    }
    return null;
}

function pinned() {
    try {
        const { version } = JSON.parse(fs.readFileSync(path.join(__dirname, "..", "version.json"), "utf8"));
        return version ? `peekaboo==${version}` : "peekaboo";
    } catch {
        return "peekaboo";
    }
}

try {
    if (!commandExists()) {
        const pip = findPip();
        if (pip) {
            spawnSync(pip, ["install", "--quiet", "--extra-index-url", ORG_INDEX_URL, pinned()], { stdio: "ignore", timeout: 25000 });
        }
    }
} catch {
    // Never block session start over an install hiccup.
}
