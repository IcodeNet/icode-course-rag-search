import { EventEmitter } from "node:events";
import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { chosenModel, EXIT, hasModel, installHelp, main } from "./local-model.mjs";
import { EMBEDDING_MODEL } from "./python-env.mjs";

/** A pretend Ollama. `installed`, `running` and `models` are its state; `calls` records every command. */
function ollama({ installed = true, running = false, models = [], starts = true, pullCode = 0 } = {}) {
  const state = { running, models: [...models], calls: [], out: [], killed: false };
  const options = {
    env: {},
    platform: "darwin",
    log: (text) => state.out.push(text),
    error: (text) => state.out.push(text),
    wait: async () => {},
    attempts: 3,
    run: () => (installed ? { status: 0, stdout: "ollama version is 1" } : { error: new Error("ENOENT") }),
    fetchImpl: async () => {
      if (!state.running) throw new Error("refused");
      return { ok: true, json: async () => ({ models: state.models.map((name) => ({ name })) }) };
    },
    launch: (command, args, { env }) => {
      state.calls.push([command, ...args].join(" "));
      state.host = env.OLLAMA_HOST;
      const child = new EventEmitter();
      child.unref = () => {};
      child.kill = () => (state.killed = true);
      if (args[0] === "serve") state.running = starts;
      if (args[0] === "pull") queueMicrotask(() => child.emit("close", pullCode));
      return child;
    },
  };
  return { state, options };
}

describe("local-model", () => {
  it("does nothing when Ollama runs and has the model", async () => {
    const { state, options } = ollama({ running: true, models: ["all-minilm:22m"] });
    expect(await main(options)).toBe(EXIT.ready);
    expect(state.calls).toEqual([]);
  });

  it("starts Ollama on this computer only, then downloads the model", async () => {
    const { state, options } = ollama();
    expect(await main(options)).toBe(EXIT.ready);
    expect(state.calls).toEqual(["ollama serve", "ollama pull all-minilm:22m"]);
    expect(state.host).toBe("127.0.0.1:11434");
  });

  it("prints the download link and installs nothing when Ollama is missing", async () => {
    const { state, options } = ollama({ installed: false });
    expect(await main(options)).toBe(EXIT.notInstalled);
    expect(state.calls).toEqual([]);
    expect(state.out.join("\n")).toContain("https://ollama.com/download");
  });

  it("stops the server it started when that server never answers", async () => {
    const { state, options } = ollama({ starts: false });
    expect(await main(options)).toBe(EXIT.failed);
    expect(state.killed).toBe(true);
  });

  it("reports a failed download", async () => {
    const { state, options } = ollama({ running: true, pullCode: 1 });
    expect(await main(options)).toBe(EXIT.failed);
    expect(state.out.join("\n")).toContain("failed");
  });

  it("uses COURSE_EMBEDDING_MODEL, and refuses anything that is not a model name", async () => {
    const { state, options } = ollama({ running: true, models: ["all-minilm:22m"] });
    expect(await main({ ...options, env: { COURSE_EMBEDDING_MODEL: "all-minilm:33m" } })).toBe(EXIT.ready);
    expect(state.calls).toEqual(["ollama pull all-minilm:33m"]);
    expect(chosenModel({ COURSE_EMBEDDING_MODEL: "--insecure x" })).toBeNull();
    expect(await main({ ...options, env: { COURSE_EMBEDDING_MODEL: "--insecure x" } })).toBe(EXIT.failed);
  });

  it("does not take another size of a model for the default one", () => {
    expect(hasModel(["all-minilm:22m"], "all-minilm:22m")).toBe(true);
    expect(hasModel(["all-minilm:33m"], "all-minilm:22m")).toBe(false);
    expect(hasModel(["all-minilm:latest"], "all-minilm:22m")).toBe(false);
  });

  it("prepares the model that `npm run help` names", () => {
    const { config } = JSON.parse(readFileSync(new URL("../package.json", import.meta.url), "utf8"));
    expect(config.embeddingModel).toBe(EMBEDDING_MODEL);
  });

  it("gives help for each system", () => {
    for (const platform of ["darwin", "linux", "win32"]) expect(installHelp(platform)).toContain("https://ollama.com/download");
    expect(installHelp("darwin")).toContain("brew install ollama");
    expect(installHelp("win32")).not.toContain("brew");
  });
});
