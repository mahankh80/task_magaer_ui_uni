export type Priority = "low" | "medium" | "high";
export type Status = "todo" | "done";

export interface Task {
  id: number;
  title: string;
  description: string;
  priority: Priority;
  status: Status;
  created_at: string;
  due_date: string | null;
  tag: string | null;
}

export interface Stats {
  total: number;
  todo: number;
  done: number;
  overdue: number;
  high_priority: number;
}

export interface TaskFormData {
  title: string;
  description: string;
  priority: Priority;
  status: Status;
  due_date: string;
  tag: string;
}

export interface Filters {
  status: Status | "";
  priority: Priority | "";
  tag: string;
}
