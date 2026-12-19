"use client";

import { useEffect, useId, useRef, useState } from "react";
import { Check, ChevronDown } from "lucide-react";

export function ThemedSelect({ label, value, options, onChange }) {
  const [open, setOpen] = useState(false);
  const root = useRef(null);
  const trigger = useRef(null);
  const items = useRef([]);
  const id = useId();
  const selected = options.findIndex((option) => option.value === value);

  useEffect(() => {
    if (!open) return;
    items.current[Math.max(0, selected)]?.focus();
    const dismiss = (event) => {
      if (!root.current?.contains(event.target)) setOpen(false);
    };
    document.addEventListener("pointerdown", dismiss);
    return () => document.removeEventListener("pointerdown", dismiss);
  }, [open, selected]);

  return (
    <div className="themed-select" ref={root} onBlur={(event) => {
      if (!event.currentTarget.contains(event.relatedTarget)) setOpen(false);
    }} onKeyDown={(event) => {
      if (event.key === "Escape") {
        event.preventDefault();
        setOpen(false);
        trigger.current?.focus();
      }
    }}>
      <button ref={trigger} type="button" className="themed-select-trigger"
        aria-label={`${label}: ${options[selected]?.label ?? "Choose"}`}
        aria-haspopup="menu" aria-expanded={open} aria-controls={open ? id : undefined}
        onClick={() => setOpen((previous) => !previous)}
        onKeyDown={(event) => {
          if (event.key === "ArrowDown" || event.key === "ArrowUp") {
            event.preventDefault();
            setOpen(true);
          }
        }}>
        <span>{options[selected]?.label ?? "Choose"}</span>
        <ChevronDown size={15} aria-hidden="true" />
      </button>
      {open && <div id={id} role="menu" aria-label={label} className="themed-select-options">
        {options.map((option, index) => (
          <button key={option.value} ref={(element) => { items.current[index] = element; }}
            type="button" role="menuitemradio" aria-checked={option.value === value}
            tabIndex={-1} onKeyDown={(event) => {
              let next;
              if (event.key === "ArrowDown") next = (index + 1) % options.length;
              if (event.key === "ArrowUp") next = (index - 1 + options.length) % options.length;
              if (event.key === "Home") next = 0;
              if (event.key === "End") next = options.length - 1;
              if (next !== undefined) { event.preventDefault(); items.current[next]?.focus(); }
            }} onClick={() => {
              onChange(option.value);
              setOpen(false);
              trigger.current?.focus();
            }}>
            <span>{option.label}</span>
            {option.value === value && <Check size={15} aria-hidden="true" />}
          </button>
        ))}
      </div>}
    </div>
  );
}
