import { AnimatePresence, motion } from "framer-motion";
import { Download, Loader2, Plus, Upload, Zap } from "lucide-react";
import { useCallback, useEffect, useMemo, useState } from "react";
import {
  createTask,
  deleteTask,
  exportTasks,
  fetchStats,
  fetchTasks,
  importTasks,
  toggleTaskStatus,
  updateTask,
} from "./api";
import { BackgroundOrbs } from "./components/BackgroundOrbs";
import { DeleteModal } from "./components/DeleteModal";
import { EmptyState } from "./components/EmptyState";
import { FiltersBar } from "./components/FiltersBar";
import { StatsBar } from "./components/StatsBar";
import { TaskCard } from "./components/TaskCard";
import { TaskModal } from "./components/TaskModal";
import { ThemeToggle } from "./components/ThemeToggle";
import { ToastContainer, type ToastItem } from "./components/Toast";
import { useTheme } from "./hooks/useTheme";
import type { Filters, Stats, Task, TaskFormData } from "./types";

const defaultFilters: Filters = { status: "", priority: "", tag: "" };

export default function App() {
  const { theme, toggleTheme } = useTheme();
  const [tasks, setTasks] = useState<Task[]>([]);
  const [stats, setStats] = useState<Stats | null>(null);
  const [filters, setFilters] = useState<Filters>(defaultFilters);
  const [loading, setLoading] = useState(true);
  const [actionLoading, setActionLoading] = useState(false);
  const [modalOpen, setModalOpen] = useState(false);
  const [editingTask, setEditingTask] = useState<Task | null>(null);
  const [deletingTask, setDeletingTask] = useState<Task | null>(null);
  const [toasts, setToasts] = useState<ToastItem[]>([]);

  const hasActiveFilters = Boolean(
    filters.status || filters.priority || filters.tag.trim(),
  );

  const toast = useCallback((message: string, type: ToastItem["type"] = "success") => {
    const id = crypto.randomUUID();
    setToasts((prev) => [...prev, { id, message, type }]);
    setTimeout(() => {
      setToasts((prev) => prev.filter((t) => t.id !== id));
    }, 4000);
  }, []);

  const dismissToast = useCallback((id: string) => {
    setToasts((prev) => prev.filter((t) => t.id !== id));
  }, []);

  const refresh = useCallback(async () => {
    setLoading(true);
    try {
      const [taskList, statsData] = await Promise.all([
        fetchTasks(filters),
        fetchStats(),
      ]);
      setTasks(taskList);
      setStats(statsData);
    } catch (err) {
      toast(
        err instanceof Error ? err.message : "خطا در بارگذاری داده‌ها",
        "error",
      );
    } finally {
      setLoading(false);
    }
  }, [filters, toast]);

  useEffect(() => {
    const delay = filters.tag ? 300 : 0;
    const timer = setTimeout(() => {
      void refresh();
    }, delay);
    return () => clearTimeout(timer);
  }, [refresh]);

  const handleSave = async (data: TaskFormData, task: Task | null) => {
    if (task) {
      const hadDue = Boolean(task.due_date);
      const hadTag = Boolean(task.tag);
      await updateTask(task.id, {
        title: data.title,
        description: data.description,
        priority: data.priority,
        status: data.status,
        due_date: data.due_date || undefined,
        tag: data.tag || undefined,
        clear_due_date: hadDue && !data.due_date,
        clear_tag: hadTag && !data.tag,
      });
      toast("تسک با موفقیت ویرایش شد.");
    } else {
      await createTask(data);
      toast("تسک جدید اضافه شد.");
    }
    await refresh();
  };

  const handleToggle = async (task: Task) => {
    try {
      await toggleTaskStatus(task);
      toast(
        task.status === "todo"
          ? "تسک انجام‌شده علامت‌گذاری شد."
          : "تسک به لیست انتظار برگشت.",
      );
      await refresh();
    } catch (err) {
      toast(err instanceof Error ? err.message : "خطا", "error");
    }
  };

  const handleDelete = async () => {
    if (!deletingTask) return;
    setActionLoading(true);
    try {
      await deleteTask(deletingTask.id);
      toast("تسک حذف شد.");
      setDeletingTask(null);
      await refresh();
    } catch (err) {
      toast(err instanceof Error ? err.message : "خطا در حذف", "error");
    } finally {
      setActionLoading(false);
    }
  };

  const handleImport = async () => {
    setActionLoading(true);
    try {
      const res = await importTasks();
      toast(res.message, res.count ? "success" : "error");
      await refresh();
    } catch (err) {
      toast(err instanceof Error ? err.message : "خطا در import", "error");
    } finally {
      setActionLoading(false);
    }
  };

  const handleExport = async () => {
    setActionLoading(true);
    try {
      const res = await exportTasks();
      toast(res.message);
    } catch (err) {
      toast(err instanceof Error ? err.message : "خطا در export", "error");
    } finally {
      setActionLoading(false);
    }
  };

  const sortedTasks = useMemo(
    () =>
      [...tasks].sort((a, b) => {
        if (a.status !== b.status) return a.status === "todo" ? -1 : 1;
        const order = { high: 0, medium: 1, low: 2 };
        return order[a.priority] - order[b.priority];
      }),
    [tasks],
  );

  return (
    <div className="relative min-h-screen">
      <BackgroundOrbs />
      <ToastContainer toasts={toasts} onDismiss={dismissToast} />

      <div className="relative mx-auto max-w-5xl px-4 py-8 sm:px-6 lg:py-12">
        <motion.header
          initial={{ opacity: 0, y: -16 }}
          animate={{ opacity: 1, y: 0 }}
          className="mb-10 flex flex-col gap-6 sm:flex-row sm:items-center sm:justify-between"
        >
          <div>
            <h1 className="text-3xl font-bold tracking-tight sm:text-4xl">
              <span className="gradient-text">TaskFlow</span>
              <span className="mr-2 text-muted">| مدیریت کارها</span>
            </h1>
            <p className="mt-2 text-sm text-muted">
              تسک‌های خود را با طراحی مدرن، فیلتر هوشمند و انیمیشن‌های روان مدیریت کنید.
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-2">
            <ThemeToggle theme={theme} onToggle={toggleTheme} />
            <motion.button
              type="button"
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
              onClick={handleImport}
              disabled={actionLoading}
              className="btn-ghost flex items-center gap-2"
            >
              <Upload className="h-4 w-4" />
              Import
            </motion.button>
            <motion.button
              type="button"
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
              onClick={handleExport}
              disabled={actionLoading}
              className="btn-ghost flex items-center gap-2"
            >
              <Download className="h-4 w-4" />
              Export
            </motion.button>
            <motion.button
              type="button"
              whileHover={{ scale: 1.03 }}
              whileTap={{ scale: 0.97 }}
              onClick={() => {
                setEditingTask(null);
                setModalOpen(true);
              }}
              className="btn-primary flex items-center gap-2"
            >
              <Plus className="h-4 w-4" />
              تسک جدید
            </motion.button>
          </div>
        </motion.header>

        <section className="mb-8">
          <StatsBar stats={stats} loading={loading} />
        </section>

        <section className="mb-6">
          <FiltersBar
            filters={filters}
            onChange={setFilters}
            onClear={() => setFilters(defaultFilters)}
            hasActiveFilters={hasActiveFilters}
          />
        </section>

        <section>
          <div className="mb-4 flex items-center justify-between">
            <h2 className="flex items-center gap-2 text-sm font-semibold text-[var(--text)]">
              <Zap className="h-4 w-4 text-accent-glow" />
              لیست تسک‌ها
              {!loading && (
                <span className="rounded-full border border-[var(--border)] bg-[var(--input-bg)] px-2 py-0.5 text-xs text-muted">
                  {tasks.length}
                </span>
              )}
            </h2>
            {loading && (
              <Loader2 className="h-4 w-4 animate-spin text-accent" />
            )}
          </div>

          {loading && tasks.length === 0 ? (
            <div className="flex justify-center py-24">
              <motion.div
                animate={{ rotate: 360 }}
                transition={{ duration: 1, repeat: Infinity, ease: "linear" }}
              >
                <Loader2 className="h-10 w-10 text-accent" />
              </motion.div>
            </div>
          ) : sortedTasks.length === 0 ? (
            <EmptyState
              filtered={hasActiveFilters}
              onAdd={() => {
                setEditingTask(null);
                setModalOpen(true);
              }}
            />
          ) : (
            <motion.ul className="flex flex-col gap-3" layout>
              <AnimatePresence mode="popLayout">
                {sortedTasks.map((task, index) => (
                  <li key={task.id}>
                    <TaskCard
                      task={task}
                      index={index}
                      onToggle={handleToggle}
                      onEdit={(t) => {
                        setEditingTask(t);
                        setModalOpen(true);
                      }}
                      onDelete={setDeletingTask}
                    />
                  </li>
                ))}
              </AnimatePresence>
            </motion.ul>
          )}
        </section>
      </div>

      <TaskModal
        open={modalOpen}
        task={editingTask}
        onClose={() => {
          setModalOpen(false);
          setEditingTask(null);
        }}
        onSave={handleSave}
      />

      <DeleteModal
        task={deletingTask}
        onClose={() => setDeletingTask(null)}
        onConfirm={handleDelete}
        loading={actionLoading}
      />
    </div>
  );
}
