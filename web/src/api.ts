import type { Filters, Stats, Task, TaskFormData } from "./types";

async function request<T>(url: string, init?: RequestInit): Promise<T> {
  const res = await fetch(url, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...init?.headers,
    },
  });
  if (!res.ok) {
    const body = await res.json().catch(() => ({}));
    const detail =
      typeof body.detail === "string"
        ? body.detail
        : "خطایی رخ داد. لطفاً دوباره تلاش کنید.";
    throw new Error(detail);
  }
  if (res.status === 204) return undefined as T;
  return res.json() as Promise<T>;
}

export async function fetchStats(): Promise<Stats> {
  return request<Stats>("/api/stats");
}

export async function fetchTasks(filters: Filters): Promise<Task[]> {
  const params = new URLSearchParams();
  if (filters.status) params.set("status", filters.status);
  if (filters.priority) params.set("priority", filters.priority);
  if (filters.tag.trim()) params.set("tag", filters.tag.trim());
  const qs = params.toString();
  return request<Task[]>(`/api/tasks${qs ? `?${qs}` : ""}`);
}

export async function createTask(data: TaskFormData): Promise<Task> {
  return request<Task>("/api/tasks", {
    method: "POST",
    body: JSON.stringify({
      title: data.title,
      description: data.description,
      priority: data.priority,
      due_date: data.due_date || null,
      tag: data.tag || null,
    }),
  });
}

export async function updateTask(
  id: number,
  data: Partial<TaskFormData> & { clear_due_date?: boolean; clear_tag?: boolean },
): Promise<Task> {
  return request<Task>(`/api/tasks/${id}`, {
    method: "PATCH",
    body: JSON.stringify({
      title: data.title,
      description: data.description,
      priority: data.priority,
      status: data.status,
      due_date: data.due_date || undefined,
      tag: data.tag,
      clear_due_date: data.clear_due_date,
      clear_tag: data.clear_tag,
    }),
  });
}

export async function deleteTask(id: number): Promise<Task> {
  return request<Task>(`/api/tasks/${id}`, { method: "DELETE" });
}

export async function importTasks(): Promise<{ message: string; count: number | null }> {
  return request("/api/import", { method: "POST" });
}

export async function exportTasks(): Promise<{ message: string; count: number | null }> {
  return request("/api/export", { method: "POST" });
}

export async function toggleTaskStatus(task: Task): Promise<Task> {
  return updateTask(task.id, {
    status: task.status === "todo" ? "done" : "todo",
  });
}
