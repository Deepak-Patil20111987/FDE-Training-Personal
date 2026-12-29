import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";
import { RUN } from "../test/fixtures";
import { ApprovalPanel } from "./ApprovalPanel";

describe("ApprovalPanel", () => {
  it("shows triage and cited sources", () => {
    render(<ApprovalPanel run={RUN} onDecision={() => {}} />);
    expect(screen.getByTestId("run-status")).toHaveTextContent("awaiting_approval");
    expect(screen.getByText(/SOP-01-ssi-mismatch/)).toBeInTheDocument();
  });

  it("approves the proposed message unchanged", async () => {
    const onDecision = vi.fn();
    render(<ApprovalPanel run={RUN} onDecision={onDecision} />);
    await userEvent.click(screen.getByRole("button", { name: "Approve" }));
    expect(onDecision).toHaveBeenCalledWith("approve", undefined);
  });

  it("sends an edit when the draft changes", async () => {
    const onDecision = vi.fn();
    render(<ApprovalPanel run={RUN} onDecision={onDecision} />);
    const box = screen.getByLabelText("Draft message");
    await userEvent.clear(box);
    await userEvent.type(box, "Edited");
    await userEvent.click(screen.getByRole("button", { name: "Approve edited" }));
    expect(onDecision).toHaveBeenCalledWith("edit", "Edited");
  });

  it("rejects", async () => {
    const onDecision = vi.fn();
    render(<ApprovalPanel run={RUN} onDecision={onDecision} />);
    await userEvent.click(screen.getByRole("button", { name: "Reject" }));
    expect(onDecision).toHaveBeenCalledWith("reject");
  });

  it("hides actions once decided", () => {
    render(<ApprovalPanel run={{ ...RUN, status: "done" }} onDecision={() => {}} />);
    expect(screen.queryByRole("button", { name: "Approve" })).not.toBeInTheDocument();
    expect(screen.getByLabelText("Draft message")).toBeDisabled();
  });
});
