import { motion } from "framer-motion";
import { Inbox, Sparkles } from "lucide-react";

interface EmptyStateProps {
  filtered: boolean;
  onAdd: () => void;
}

export function EmptyState({ filtered, onAdd }: EmptyStateProps) {
  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      className="flex flex-col items-center justify-center py-20 text-center"
    >
      <motion.div
        animate={{ y: [0, -8, 0] }}
        transition={{ duration: 3, repeat: Infinity, ease: "easeInOut" }}
        className="relative mb-6"
      >
        <div className="absolute inset-0 rounded-full bg-violet-500/20 blur-2xl" />
        <div className="relative flex h-24 w-24 items-center justify-center rounded-3xl bg-gradient-to-br from-violet-600/30 to-indigo-600/20 ring-1 ring-[var(--border)]">
          <Inbox className="h-10 w-10 text-violet-500 dark:text-violet-300" />
        </div>
        <Sparkles className="absolute -left-2 -top-2 h-5 w-5 text-amber-500/80 dark:text-amber-400/80" />
      </motion.div>

      <h3 className="text-lg font-semibold text-[var(--text)]">
        {filtered ? "تسکی با این فیلتر یافت نشد" : "هنوز تسکی ندارید"}
      </h3>
      <p className="mt-2 max-w-sm text-sm text-muted">
        {filtered
          ? "فیلترها را تغییر دهید یا پاک کنید تا همه تسک‌ها نمایش داده شوند."
          : "اولین تسک خود را اضافه کنید و مدیریت کارها را شروع کنید."}
      </p>

      {!filtered && (
        <motion.button
          type="button"
          whileHover={{ scale: 1.03 }}
          whileTap={{ scale: 0.97 }}
          onClick={onAdd}
          className="btn-primary mt-8"
        >
          افزودن اولین تسک
        </motion.button>
      )}
    </motion.div>
  );
}
