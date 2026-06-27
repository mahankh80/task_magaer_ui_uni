import { motion } from "framer-motion";
import {
  Calendar,
  Check,
  Hash,
  Pencil,
  Trash2,
} from "lucide-react";
import type { Task } from "../types";
import { formatDate, isOverdue, PRIORITY_LABELS, PRIORITY_STYLES } from "../utils";

interface TaskCardProps {
  task: Task;
  index: number;
  onToggle: (task: Task) => void;
  onEdit: (task: Task) => void;
  onDelete: (task: Task) => void;
}

export function TaskCard({
  task,
  index,
  onToggle,
  onEdit,
  onDelete,
}: TaskCardProps) {
  const priorityStyle = PRIORITY_STYLES[task.priority];
  const overdue = isOverdue(task);
  const done = task.status === "done";

  return (
    <motion.article
      layout
      initial={{ opacity: 0, y: 24, scale: 0.97 }}
      animate={{ opacity: 1, y: 0, scale: 1 }}
      exit={{ opacity: 0, x: -40, scale: 0.95, transition: { duration: 0.25 } }}
      transition={{
        delay: index * 0.04,
        type: "spring",
        stiffness: 380,
        damping: 30,
      }}
      whileHover={{ y: -2 }}
      className={`glass group relative overflow-hidden rounded-2xl p-5 shadow-card transition-shadow duration-300 hover:shadow-glow ${
        done ? "opacity-75" : ""
      } ${overdue ? "ring-1 ring-amber-500/40" : ""}`}
    >
      <div
        className={`absolute inset-y-0 right-0 w-1 bg-gradient-to-b ${
          task.priority === "high"
            ? "from-rose-500 to-pink-600"
            : task.priority === "medium"
              ? "from-amber-500 to-orange-500"
              : "from-sky-500 to-cyan-500"
        } opacity-80`}
      />

      <div className="flex gap-4 pr-3">
        <motion.button
          type="button"
          whileTap={{ scale: 0.9 }}
          onClick={() => onToggle(task)}
          className={`mt-0.5 flex h-7 w-7 shrink-0 items-center justify-center rounded-full border-2 transition-all duration-300 ${
            done
              ? "border-emerald-500 bg-emerald-500/20 text-emerald-400"
              : "border-[var(--border)] hover:border-accent hover:bg-accent/10"
          }`}
          aria-label={done ? "بازگردانی به لیست" : "علامت‌گذاری انجام‌شده"}
        >
          {done && (
            <motion.span
              initial={{ scale: 0 }}
              animate={{ scale: 1 }}
              transition={{ type: "spring", stiffness: 500 }}
            >
              <Check className="h-4 w-4" />
            </motion.span>
          )}
        </motion.button>

        <div className="min-w-0 flex-1">
          <div className="flex flex-wrap items-start justify-between gap-2">
            <h3
              className={`text-base font-semibold text-[var(--text)] ${
                done ? "line-through opacity-60" : ""
              }`}
            >
              {task.title}
            </h3>
            <span
              className={`inline-flex items-center gap-1.5 rounded-full border px-2.5 py-0.5 text-xs font-medium ${priorityStyle.badge} ${priorityStyle.glow}`}
            >
              <span className={`h-1.5 w-1.5 rounded-full ${priorityStyle.dot}`} />
              {PRIORITY_LABELS[task.priority]}
            </span>
          </div>

          {task.description && (
            <p
              className={`mt-2 text-sm leading-relaxed text-muted ${
                done ? "line-through opacity-60" : ""
              }`}
            >
              {task.description}
            </p>
          )}

          <div className="mt-4 flex flex-wrap items-center gap-3 text-xs text-subtle">
            {task.tag && (
              <span className="inline-flex items-center gap-1 rounded-lg border border-[var(--border)] bg-[var(--input-bg)] px-2 py-1 text-muted">
                <Hash className="h-3 w-3 text-accent-glow" />
                {task.tag}
              </span>
            )}
            <span className="inline-flex items-center gap-1">
              <Calendar className="h-3 w-3" />
              ایجاد: {formatDate(task.created_at)}
            </span>
            {task.due_date && (
              <span
                className={`inline-flex items-center gap-1 ${
                  overdue ? "font-medium text-amber-400" : ""
                }`}
              >
                <Calendar className="h-3 w-3" />
                سررسید: {formatDate(task.due_date)}
                {overdue && " (عقب‌افتاده)"}
              </span>
            )}
            <span className="text-subtle">#{task.id}</span>
          </div>
        </div>

        <div className="flex shrink-0 flex-col gap-1 opacity-0 transition-opacity duration-200 group-hover:opacity-100 sm:opacity-100">
          <motion.button
            type="button"
            whileHover={{ scale: 1.08 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => onEdit(task)}
            className="rounded-lg p-2 text-muted transition-colors hover:bg-[var(--input-bg)] hover:text-violet-500 dark:hover:text-violet-300"
            aria-label="ویرایش"
          >
            <Pencil className="h-4 w-4" />
          </motion.button>
          <motion.button
            type="button"
            whileHover={{ scale: 1.08 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => onDelete(task)}
            className="rounded-lg p-2 text-muted transition-colors hover:bg-rose-500/10 hover:text-rose-500 dark:hover:text-rose-400"
            aria-label="حذف"
          >
            <Trash2 className="h-4 w-4" />
          </motion.button>
        </div>
      </div>
    </motion.article>
  );
}
