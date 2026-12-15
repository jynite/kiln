#!/usr/bin/env node
// npx kiln-novel: install Kiln into Claude Code, Codex, any other coding agent, or a chat assistant.
"use strict";

const { spawnSync } = require("child_process");
const fs = require("fs");
const os = require("os");
const path = require("path");

const ROOT = path.join(__dirname, "..");
const REPO = "jynite/kiln";
const HOSTS = {
  claude: [["plugin", "marketplace", "add", REPO], ["plugin", "install", "kiln@kiln"]],
  codex: [["plugin", "marketplace", "add", REPO], ["plugin", "add", "kiln@kiln"]],
};
// Folders and files an agent needs to follow AGENTS.md (the package ships exactly these).
const AGENT_FILES = ["AGENTS.md", "agents", "commands", "rules", "scripts", "skills", "templates", "The-Kiln-Structure", "chat", "LICENSE"];

const HELP = `Kiln: a novel-writing tool for LLMs

  npx kiln-novel              install into every agent found: Claude Code, Codex
  npx kiln-novel claude       install the Claude Code plugin
  npx kiln-novel codex        install the Codex plugin
  npx kiln-novel agents [dir] copy Kiln for Cursor, Gemini CLI, OpenCode and others (default ~/.kiln)
  npx kiln-novel chat         save kiln-prompt.md here, for ChatGPT, Claude.ai, Gemini

Python 3.8+ must be on PATH for the agent installs.`;

function found(cmd) {
  return spawnSync(cmd, ["--version"], { shell: true, stdio: "ignore" }).status === 0;
}

function installHost(name) {
  if (!found(name)) {
    console.log(`- ${name}: not found on PATH, skipped`);
    return false;
  }
  for (const args of HOSTS[name]) {
    console.log(`> ${name} ${args.join(" ")}`);
    // Fixed arguments only; shell is needed so Windows finds .cmd shims.
    const r = spawnSync(name, args, { shell: true, stdio: "inherit" });
    if (r.status !== 0) {
      console.log(`- ${name}: "${args.join(" ")}" failed (exit ${r.status})`);
      return false;
    }
  }
  console.log(`+ ${name}: Kiln installed. Start a new ${name === "claude" ? "Claude Code" : "Codex"} session.`);
  return true;
}

function copyAgents(dest) {
  dest = path.resolve(dest || path.join(os.homedir(), ".kiln"));
  for (const rel of AGENT_FILES) {
    fs.cpSync(path.join(ROOT, rel), path.join(dest, rel), { recursive: true });
  }
  console.log(`+ Kiln copied to ${dest}`);
  console.log(`  Open your novel's folder in your agent and tell it: "Read ${path.join(dest, "AGENTS.md")} and follow it."`);
}

function saveChatPrompt() {
  const dest = path.resolve("kiln-prompt.md");
  fs.copyFileSync(path.join(ROOT, "chat", "kiln-prompt.md"), dest);
  console.log(`+ Saved ${dest}`);
  console.log("  Paste it into your chat assistant as the system prompt or custom instructions, or upload it as the first message.");
}

function main(argv) {
  const [cmd, arg] = argv;
  if (cmd === "-h" || cmd === "--help" || cmd === "help") return console.log(HELP), 0;
  if (cmd === "claude" || cmd === "codex") return installHost(cmd) ? 0 : 1;
  if (cmd === "agents") return copyAgents(arg), 0;
  if (cmd === "chat") return saveChatPrompt(), 0;
  if (cmd) return console.log(`Unknown command: ${cmd}\n\n${HELP}`), 1;

  const done = Object.keys(HOSTS).filter(installHost);
  if (!done.length) {
    console.log("\nNo Claude Code or Codex found. For another agent run: npx kiln-novel agents");
    console.log("For a chat assistant run: npx kiln-novel chat");
  }
  return 0;
}

process.exitCode = main(process.argv.slice(2));
