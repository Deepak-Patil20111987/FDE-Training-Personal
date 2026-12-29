import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";
import { BREAKS } from "../test/fixtures";
import { BreakList } from "./BreakList";

describe("BreakList", () => {
  it("renders an empty state", () => {
    render(<BreakList breaks={[]} selectedId={null} onSelect={() => {}} />);
    expect(screen.getByText("No open breaks.")).toBeInTheDocument();
  });

  it("calls onSelect with the break id", async () => {
    const onSelect = vi.fn();
    render(<BreakList breaks={BREAKS} selectedId="B-001" onSelect={onSelect} />);
    await userEvent.click(screen.getByRole("button", { name: /B-002/ }));
    expect(onSelect).toHaveBeenCalledWith("B-002");
    expect(screen.getByRole("button", { name: /B-001/ })).toHaveAttribute("aria-pressed", "true");
  });
});
