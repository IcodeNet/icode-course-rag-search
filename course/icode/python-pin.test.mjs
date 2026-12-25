import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { EMBEDDING_MODEL } from "./python-env.mjs";

describe("the pinned embedding model", () => {
  it("is the same in package.json, python-env.mjs and the lessons' course_support/live.py", () => {
    const { config } = JSON.parse(readFileSync(new URL("../package.json", import.meta.url), "utf8"));
    const live = readFileSync(new URL("../../src/course_support/live.py", import.meta.url), "utf8");
    expect(config.embeddingModel).toBe(EMBEDDING_MODEL);
    expect(live).toMatch(new RegExp(`^PINNED_EMBEDDING_MODEL = "${EMBEDDING_MODEL.replace(/[.]/g, "\\.")}"$`, "m"));
  });
});
