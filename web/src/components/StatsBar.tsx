import { motion } from "framer-motion";
import {
  AlertTriangle,
  CheckCircle2,
  Circle,
  Flame,
  ListTodo,
} from "lucide-react";
import type { Stats } from "../types";

const cards = [
  {
    key: "total" as const,
    label: "کل تسک‌ها",
    icon: ListTodo,
    gradient: "from-violet-500/20 to-indigo-500/10",
    iconColor: "text-violet-400",
    ring: "ring-violet-500/20",
  },
  {
    key: "todo" as const,
    label: "در انتظار",
    icon: Circle,
    gradient: "from-sky-500/20 to-blue-500/10",
    iconColor: "text-sky-400",
    ring: "ring-sky-500/20",
  },
  {
    key: "done" as const,
    label: "انجام‌شده",
    icon: CheckCircle2,
    gradient: "from-emerald-500/20 to-teal-500/10",
    iconColor: "text-emerald-400",
    ring: "ring-emerald-500/20",
  },
  {
    key: "overdue" as const,
    label: "عقب‌افتاده",
    icon: AlertTriangle,
    gradient: "from-amber-500/20 to-orange-500/10",
    iconColor: "text-amber-400",
    ring: "ring-amber-500/20",
  },
  {
    key: "high_priority" as const,
    label: "اولویت بالا",
    icon: Flame,
    gradient: "from-rose-500/20 to-pink-500/10",
    iconColor: "text-rose-400",
    ring: "ring-rose-500/20",
  },
];

interface StatsBarProps {
  stats: Stats | null;
  loading: boolean;
}

export function StatsBar({ stats, loading }: StatsBarProps) {
  return (
    <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-5 lg:gap-4">
      {cards.map((card, i) => {
        const Icon = card.icon;
        const value = stats ? stats[card.key] : "—";
        return (
          <motion.div
            key={card.key}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: i * 0.06, duration: 0.4 }}
            whileHover={{ y: -4, transition: { duration: 0.2 } }}
            className={`glass group relative overflow-hidden rounded-2xl p-4 shadow-card ring-1 ${card.ring}`}
          >
            <div
              className={`absolute inset-0 bg-gradient-to-br ${card.gradient} opacity-0 transition-opacity duration-300 group-hover:opacity-100`}
            />
            <div className="relative flex items-start justify-between">
              <div>
                <p className="text-xs font-medium text-muted">{card.label}</p>
                <motion.p
                  key={String(value)}
                  initial={{ opacity: 0, scale: 0.8 }}
                  animate={{ opacity: 1, scale: 1 }}
                  className="mt-1 text-2xl font-bold text-[var(--text)]"
                >
                  {loading ? (
                    <span className="inline-block h-8 w-10 animate-pulse rounded bg-[var(--input-bg)]" />
                  ) : (
                    value
                  )}
                </motion.p>
              </div>
              <div
                className={`rounded-xl border border-[var(--border)] bg-[var(--input-bg)] p-2.5 ${card.iconColor} transition-transform duration-300 group-hover:scale-110`}
              >
                <Icon className="h-5 w-5" />
              </div>
            </div>
          </motion.div>
        );
      })}
    </div>
  );
}
