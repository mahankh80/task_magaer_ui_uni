import { AnimatePresence, motion } from "framer-motion";
import { X } from "lucide-react";
import { useEffect, useState } from "react";
import type { Task, TaskFormData } from "../types";
import { emptyForm } from "../utils";
import { SelectField } from "./SelectField";

const priorityOptions = [
  { value: "low", label: "پایین" },
  { value: "medium", label: "متوسط" },
  { value: "high", label: "بالا" },
];

const statusOptions = [
  { value: "todo", label: "در انتظار" },
  { value: "done", label: "انجام‌شده" },
];

interface TaskModalProps {
  open: boolean;
  task: Task | null;
  onClose: () => void;
  onSave: (data: TaskFormData, task: Task | null) => Promise<void>;
}

export function TaskModal({ open, task, onClose, onSave }: TaskModalProps) {
  const [form, setForm] = useState<TaskFormData>(emptyForm());
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!open) return;
    setError("");
    if (task) {
      setForm({
        title: task.title,
        description: task.description,
        priority: task.priority,
        status: task.status,
        due_date: task.due_date ?? "",
        tag: task.tag ?? "",
      });
    } else {
      setForm(emptyForm());
    }
  }, [open, task]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    if (form.title.trim().length < 3) {
      setError("عنوان باید حداقل ۳ کاراکتر باشد.");
      return;
    }
    setSaving(true);
    try {
      await onSave(form, task);
      onClose();
    } catch (err) {
      setError(err instanceof Error ? err.message : "خطا در ذخیره");
    } finally {
      setSaving(false);
    }
  };

  return (
    <AnimatePresence>
      {open && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            onClick={onClose}
            className="modal-overlay absolute inset-0"
            aria-hidden
          />
          <motion.div
            role="dialog"
            aria-modal="true"
            aria-labelledby="task-modal-title"
            initial={{ opacity: 0, scale: 0.92, y: 16 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.92, y: 16 }}
            transition={{ type: "spring", stiffness: 400, damping: 32 }}
            onClick={(e) => e.stopPropagation()}
            className="modal-panel relative z-10 w-full max-w-lg max-h-[min(85vh,720px)] overflow-y-auto rounded-3xl p-6 shadow-2xl"
          >
            <div className="mb-6 flex items-center justify-between">
              <h2 id="task-modal-title" className="text-xl font-bold gradient-text">
                {task ? "ویرایش تسک" : "تسک جدید"}
              </h2>
              <button
                type="button"
                onClick={onClose}
                className="btn-ghost !border-0 !bg-transparent !p-2"
              >
                <X className="h-5 w-5" />
              </button>
            </div>

            <form onSubmit={handleSubmit} className="space-y-4">
              <div>
                <label className="mb-1.5 block text-sm font-medium text-[var(--text)]">
                  عنوان <span className="text-rose-500 dark:text-rose-400">*</span>
                </label>
                <input
                  className="input-field"
                  value={form.title}
                  onChange={(e) => setForm({ ...form, title: e.target.value })}
                  placeholder="مثلاً: تکلیف درس مهندسی نرم‌افزار"
                  autoFocus
                />
              </div>

              <div>
                <label className="mb-1.5 block text-sm font-medium text-[var(--text)]">
                  توضیحات
                </label>
                <textarea
                  className="input-field min-h-[88px] resize-none"
                  value={form.description}
                  onChange={(e) =>
                    setForm({ ...form, description: e.target.value })
                  }
                  placeholder="جزئیات اختیاری..."
                  rows={3}
                />
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="mb-1.5 block text-sm font-medium text-[var(--text)]">
                    اولویت
                  </label>
                  <SelectField
                    value={form.priority}
                    onChange={(priority) =>
                      setForm({
                        ...form,
                        priority: priority as TaskFormData["priority"],
                      })
                    }
                    options={priorityOptions}
                  />
                </div>
                {task && (
                  <div>
                    <label className="mb-1.5 block text-sm font-medium text-[var(--text)]">
                      وضعیت
                    </label>
                    <SelectField
                      value={form.status}
                      onChange={(status) =>
                        setForm({
                          ...form,
                          status: status as TaskFormData["status"],
                        })
                      }
                      options={statusOptions}
                    />
                  </div>
                )}
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="mb-1.5 block text-sm font-medium text-[var(--text)]">
                    تاریخ سررسید
                  </label>
                  <input
                    type="date"
                    className="input-field"
                    value={form.due_date}
                    onChange={(e) =>
                      setForm({ ...form, due_date: e.target.value })
                    }
                  />
                </div>
                <div>
                  <label className="mb-1.5 block text-sm font-medium text-[var(--text)]">
                    تگ
                  </label>
                  <input
                    className="input-field"
                    value={form.tag}
                    onChange={(e) => setForm({ ...form, tag: e.target.value })}
                    placeholder="مثلاً: uni"
                  />
                </div>
              </div>

              {error && (
                <motion.p
                  initial={{ opacity: 0, y: -4 }}
                  animate={{ opacity: 1, y: 0 }}
                  className="rounded-xl bg-rose-500/10 px-3 py-2 text-sm text-rose-600 dark:text-rose-300"
                >
                  {error}
                </motion.p>
              )}

              <div className="flex gap-3 pt-2">
                <button type="button" onClick={onClose} className="btn-ghost flex-1">
                  انصراف
                </button>
                <motion.button
                  type="submit"
                  disabled={saving}
                  whileTap={{ scale: 0.98 }}
                  className="btn-primary flex-1 disabled:opacity-60"
                >
                  {saving ? "در حال ذخیره..." : task ? "ذخیره تغییرات" : "افزودن تسک"}
                </motion.button>
              </div>
            </form>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
}
