import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";
import App from "./App";
import { BREAKS, RUN, jsonResponse } from "./test/fixtures";

function mockBackend() {
  return vi.spyOn(globalThis, "fetch").mockImplementation(async (input, init) => {
    const url = String(input);
    if (url === "/api/breaks") return jsonResponse(BREAKS);
    if (url.endsWith("/run")) return jsonResponse(RUN);
    if (url.endsWith("/approval")) {
      const body = JSON.parse(init!.body as string);
      return jsonResponse({ ...RUN, status: "done", approved_by: body.reviewer });
    }
    return jsonResponse({}, 404);
  });
}

describe("App", () => {
  it("lists breaks, triages one and approves it", async () => {
    mockBackend();
    render(<App />);

    await userEvent.click(await screen.findByRole("button", { name: /B-001/ }));
    await userEvent.click(screen.getByRole("button", { name: "Triage B-001" }));
    expect(await screen.findByTestId("run-status")).toHaveTextContent("awaiting_approval");

    await userEvent.click(screen.getByRole("button", { name: "Approve" }));
    expect(await screen.findByTestId("run-status")).toHaveTextContent("done");
  });

  it("shows an error when the backend is down", async () => {
    vi.spyOn(globalThis, "fetch").mockRejectedValue(new Error("network down"));
    render(<App />);
    expect(await screen.findByRole("alert")).toHaveTextContent("network down");
  });
});
