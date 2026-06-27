import { motion } from "framer-motion";
import { Filter, Search, X } from "lucide-react";
import type { Filters } from "../types";
import { SelectField } from "./SelectField";

interface FiltersBarProps {
  filters: Filters;
  onChange: (filters: Filters) => void;
  onClear: () => void;
  hasActiveFilters: boolean;
}

const statusOptions = [
  { value: "", label: "همه وضعیت‌ها" },
  { value: "todo", label: "در انتظار" },
  { value: "done", label: "انجام‌شده" },
];

const priorityOptions = [
  { value: "", label: "همه اولویت‌ها" },
  { value: "low", label: "پایین" },
  { value: "medium", label: "متوسط" },
  { value: "high", label: "بالا" },
];

export function FiltersBar({
  filters,
  onChange,
  onClear,
  hasActiveFilters,
}: FiltersBarProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 12 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.15 }}
      className="glass flex flex-col gap-3 rounded-2xl p-4 sm:flex-row sm:items-center"
    >
      <div className="flex items-center gap-2 text-muted">
        <Filter className="h-4 w-4" />
        <span className="text-sm font-medium">فیلترها</span>
      </div>

      <div className="flex flex-1 flex-wrap items-center gap-3">
        <SelectField
          value={filters.status}
          onChange={(status) =>
            onChange({ ...filters, status: status as Filters["status"] })
          }
          options={statusOptions}
          aria-label="فیلتر وضعیت"
          className="w-auto min-w-[148px]"
        />

        <SelectField
          value={filters.priority}
          onChange={(priority) =>
            onChange({ ...filters, priority: priority as Filters["priority"] })
          }
          options={priorityOptions}
          aria-label="فیلتر اولویت"
          className="w-auto min-w-[148px]"
        />

        <div className="relative min-w-[160px] flex-1">
          <Search className="pointer-events-none absolute right-3 top-1/2 h-4 w-4 -translate-y-1/2 text-muted" />
          <input
            type="text"
            placeholder="جستجو بر اساس تگ..."
            value={filters.tag}
            onChange={(e) => onChange({ ...filters, tag: e.target.value })}
            className="input-field pr-10"
          />
        </div>

        {hasActiveFilters && (
          <motion.button
            type="button"
            initial={{ opacity: 0, scale: 0.9 }}
            animate={{ opacity: 1, scale: 1 }}
            onClick={onClear}
            className="btn-ghost flex items-center gap-1.5 !text-rose-500 hover:!text-rose-600 dark:!text-rose-300 dark:hover:!text-rose-200"
          >
            <X className="h-4 w-4" />
            پاک کردن
          </motion.button>
        )}
      </div>
    </motion.div>
  );
}
