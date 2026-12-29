import type { Break } from "../types";

interface Props {
  breaks: Break[];
  selectedId: string | null;
  onSelect: (id: string) => void;
}

export function BreakList({ breaks, selectedId, onSelect }: Props) {
  if (breaks.length === 0) return <p>No open breaks.</p>;
  return (
    <ul className="break-list" aria-label="Open breaks">
      {breaks.map((b) => (
        <li key={b.break_id}>
          <button
            type="button"
            aria-pressed={b.break_id === selectedId}
            onClick={() => onSelect(b.break_id)}
          >
            <strong>{b.break_id}</strong> · {b.trade_id}
            <br />
            <small>{b.description}</small>
          </button>
        </li>
      ))}
    </ul>
  );
}
