import { describe, expect, it, vi } from "vitest";
import { api } from "./api";
import { BREAKS, RUN, jsonResponse } from "./test/fixtures";

describe("api", () => {
  it("lists breaks", async () => {
    const fetchMock = vi.spyOn(globalThis, "fetch").mockResolvedValue(jsonResponse(BREAKS));
    await expect(api.listBreaks()).resolves.toEqual(BREAKS);
    expect(fetchMock).toHaveBeenCalledWith("/api/breaks", expect.any(Object));
  });

  it("posts a decision with the reviewer", async () => {
    const fetchMock = vi.spyOn(globalThis, "fetch").mockResolvedValue(jsonResponse(RUN));
    await api.submitDecision("B-001", "edit", "analyst-1", "new text");
    const [url, init] = fetchMock.mock.calls[0];
    expect(url).toBe("/api/breaks/B-001/approval");
    expect(JSON.parse(init!.body as string)).toEqual({
      decision: "edit",
      reviewer: "analyst-1",
      edited_message: "new text",
    });
  });

  it("throws on HTTP errors", async () => {
    vi.spyOn(globalThis, "fetch").mockResolvedValue(jsonResponse({}, 404));
    await expect(api.runAgent("NOPE")).rejects.toThrow("404");
  });
});
