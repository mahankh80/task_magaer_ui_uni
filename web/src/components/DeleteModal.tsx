import { AnimatePresence, motion } from "framer-motion";
import { AlertTriangle } from "lucide-react";
import type { Task } from "../types";
import { PRIORITY_LABELS } from "../utils";

interface DeleteModalProps {
  task: Task | null;
  onClose: () => void;
  onConfirm: () => Promise<void>;
  loading: boolean;
}

export function DeleteModal({
  task,
  onClose,
  onConfirm,
  loading,
}: DeleteModalProps) {
  return (
    <AnimatePresence>
      {task && (
        <>
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            onClick={onClose}
            className="modal-overlay fixed inset-0 z-50"
          />
          <motion.div
            initial={{ opacity: 0, scale: 0.9 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0, scale: 0.9 }}
            className="modal-panel fixed inset-x-4 top-[30%] z-50 mx-auto max-w-md rounded-3xl border border-rose-500/25 p-6 shadow-2xl"
          >
            <div className="flex flex-col items-center text-center">
              <motion.div
                initial={{ scale: 0 }}
                animate={{ scale: 1 }}
                transition={{ type: "spring", delay: 0.1 }}
                className="mb-4 flex h-14 w-14 items-center justify-center rounded-2xl bg-rose-500/15 text-rose-400"
              >
                <AlertTriangle className="h-7 w-7" />
              </motion.div>
              <h3 className="text-lg font-bold text-[var(--text)]">حذف تسک</h3>
              <p className="mt-2 text-sm text-muted">
                آیا از حذف «<span className="font-medium text-[var(--text)]">{task.title}</span>» اطمینان
                دارید؟ این عمل قابل بازگشت نیست.
              </p>
              <p className="mt-1 text-xs text-subtle">
                اولویت: {PRIORITY_LABELS[task.priority]} · #{task.id}
              </p>
            </div>

            <div className="mt-6 flex gap-3">
              <button type="button" onClick={onClose} className="btn-ghost flex-1">
                انصراف
              </button>
              <motion.button
                type="button"
                disabled={loading}
                whileTap={{ scale: 0.98 }}
                onClick={onConfirm}
                className="flex-1 rounded-xl bg-gradient-to-l from-rose-600 to-rose-500 px-4 py-2.5 text-sm font-semibold text-white shadow-[0_0_30px_-6px_rgba(244,63,94,0.5)] transition hover:brightness-110 disabled:opacity-60"
              >
                {loading ? "در حال حذف..." : "بله، حذف شود"}
              </motion.button>
            </div>
          </motion.div>
        </>
      )}
    </AnimatePresence>
  );
}
