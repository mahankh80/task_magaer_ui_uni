import type { Priority, Task } from "./types";

export const PRIORITY_LABELS: Record<Priority, string> = {
  low: "پایین",
  medium: "متوسط",
  high: "بالا",
};

export const PRIORITY_STYLES: Record<
  Priority,
  { badge: string; dot: string; glow: string }
> = {
  low: {
    badge:
      "bg-sky-500/15 text-sky-700 border-sky-500/30 dark:text-sky-300 dark:border-sky-500/25",
    dot: "bg-sky-500",
    glow: "shadow-[0_0_20px_-4px_rgba(56,189,248,0.35)]",
  },
  medium: {
    badge:
      "bg-amber-500/15 text-amber-800 border-amber-500/30 dark:text-amber-300 dark:border-amber-500/25",
    dot: "bg-amber-500",
    glow: "shadow-[0_0_20px_-4px_rgba(251,191,36,0.3)]",
  },
  high: {
    badge:
      "bg-rose-500/15 text-rose-700 border-rose-500/30 dark:text-rose-300 dark:border-rose-500/25",
    dot: "bg-rose-500",
    glow: "shadow-[0_0_20px_-4px_rgba(251,113,133,0.35)]",
  },
};

export function isOverdue(task: Task): boolean {
  if (task.status === "done" || !task.due_date) return false;
  return task.due_date < new Date().toISOString().slice(0, 10);
}

export function formatDate(iso: string | null): string {
  if (!iso) return "—";
  try {
    return new Intl.DateTimeFormat("fa-IR", {
      year: "numeric",
      month: "short",
      day: "numeric",
    }).format(new Date(iso + "T12:00:00"));
  } catch {
    return iso;
  }
}

export function emptyForm() {
  return {
    title: "",
    description: "",
    priority: "medium" as const,
    status: "todo" as const,
    due_date: "",
    tag: "",
  };
}
