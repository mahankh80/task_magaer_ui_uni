from __future__ import annotations

from todo_manager.console_fa import PersianIO
from todo_manager.models import Task
from todo_manager.service import TaskService
from todo_manager.storage import StorageError
from todo_manager.validators import (
    ValidationError,
    validate_due_date,
    validate_optional_filter_priority,
    validate_optional_filter_status,
    validate_optional_filter_tag,
    validate_priority,
    validate_status,
    validate_tag,
    validate_title,
)


class ConsoleApp:
  MENU_LINES = [
      "========================================",
      "     Todo Manager (مدیریت کارها)",
      "========================================",
      "  1. Add Task      (افزودن تسک)",
      "  2. List Tasks    (نمایش تسک‌ها)",
      "  3. Edit Task     (ویرایش تسک)",
      "  4. Delete Task   (حذف تسک)",
      "  5. Import Tasks  (ورودی گرفتن)",
      "  6. Export Tasks  (خروجی گرفتن)",
      "  7. Exit          (خروج)",
      "========================================",
  ]

  def __init__(
      self,
      service: TaskService,
      input_fn=input,
      print_fn=print,
      *,
      rtl: bool = True,
  ) -> None:
      self.service = service
      self.io = PersianIO(print_fn, input_fn, rtl=rtl)

  def run(self) -> None:
      self.io.print("Welcome to Todo Manager (به برنامه مدیریت کارها خوش آمدید).")
      while True:
          self._show_menu()
          choice = self.io.input(
              "Enter option (گزینه مورد نظر را وارد کنید): "
          ).strip()
          if choice == "1":
              self._handle_add()
          elif choice == "2":
              self._handle_list()
          elif choice == "3":
              self._handle_edit()
          elif choice == "4":
              self._handle_delete()
          elif choice == "5":
              self._handle_import()
          elif choice == "6":
              self._handle_export()
          elif choice == "7":
              self.io.print("Goodbye! (خروج از برنامه. موفق باشید!)")
              break
          else:
              self.io.print(
                  "Invalid option (گزینه نامعتبر است. عددی بین 1 تا 7 وارد کنید)."
              )

  def _show_menu(self) -> None:
      self.io.print("")
      for line in self.MENU_LINES:
          self.io.print(line)

  def _read_required(self, prompt: str, validator, error_hint: str) -> str:
      while True:
          value = self.io.input(prompt)
          try:
              return validator(value)
          except ValidationError as exc:
              self.io.print(f"Error (خطا): {exc}")
              self.io.print(error_hint)

  def _read_optional(self, prompt: str, validator) -> str | None:
      while True:
          value = self.io.input(prompt)
          if not value.strip():
              return None
          try:
              return validator(value)
          except ValidationError as exc:
              self.io.print(f"Error (خطا): {exc}")

  def _read_yes_no(self, prompt: str) -> bool:
      while True:
          answer = self.io.input(prompt).strip().lower()
          if answer in {"y", "yes", "بله", "ب"}:
              return True
          if answer in {"n", "no", "خیر", "ن"}:
              return False
          self.io.print("Please enter yes/no (لطفاً بله/خیر یا y/n وارد کنید).")

  def _ensure_tasks_or_return(self) -> bool:
      self.service.reload()
      if not self.service.has_tasks():
          self.io.print("No tasks registered (هیچ تسکی ثبت نشده است).")
          return False
      return True

  def _handle_add(self) -> None:
      self.io.print("")
      self.io.print("--- Add Task (افزودن تسک) ---")
      title = self._read_required(
          "Title (عنوان) — required, min 3 chars: ",
          validate_title,
          "Title is required (عنوان الزامی است).",
      )
      description = self.io.input("Description (توضیحات) — optional: ").strip()
      priority = self._read_required(
          "Priority (اولویت) — low / medium / high: ",
          validate_priority,
          "Invalid priority (اولویت باید low، medium یا high باشد).",
      )
      due_date = self._read_optional(
          "Due date (تاریخ سررسید) — YYYY-MM-DD, optional: ",
          validate_due_date,
      )
      tag = self._read_optional("Tag (تگ) — optional: ", validate_tag)

      try:
          task = self.service.add_task(title, description, priority, due_date, tag)
          self.io.print(
              f"Task added successfully (تسک با شناسه {task.id} اضافه شد)."
          )
      except ValidationError as exc:
          self.io.print(f"Error (خطا): {exc}")

  def _handle_list(self) -> None:
      self.io.print("")
      self.io.print("--- List Tasks (نمایش تسک‌ها) ---")
      if not self._ensure_tasks_or_return():
          return

      status = self._read_optional_filter(
          "Filter by status (فیلتر وضعیت) — todo/done, Enter for all: ",
          validate_optional_filter_status,
      )
      priority = self._read_optional_filter(
          "Filter by priority (فیلتر اولویت) — low/medium/high, Enter for all: ",
          validate_optional_filter_priority,
      )
      tag = self._read_optional_filter(
          "Filter by tag (فیلتر تگ) — Enter for all: ",
          validate_optional_filter_tag,
      )

      tasks = self.service.list_tasks(status, priority, tag)
      if not tasks:
          self.io.print("No tasks match filters (تسکی با این فیلترها یافت نشد).")
          return
      self._print_task_list(tasks)

  def _read_optional_filter(self, prompt: str, validator):
      while True:
          value = self.io.input(prompt)
          try:
              return validator(value)
          except ValidationError as exc:
              self.io.print(f"Error (خطا): {exc}")

  def _print_task_list(self, tasks: list[Task]) -> None:
      self.io.print("")
      for task in tasks:
          self._print_task_block(task)
          self.io.print("-" * 40)
      self.io.print(f"Total (تعداد): {len(tasks)} task(s)")

  def _print_task_block(self, task: Task) -> None:
      self.io.print(f"[ID: {task.id}] {task.title}")
      self.io.print(
          f"  Priority (اولویت): {task.priority}  |  "
          f"Status (وضعیت): {task.status}"
      )
      self.io.print(f"  Tag (تگ): {task.tag or '-'}")
      self.io.print(f"  Created at (تاریخ ایجاد): {task.created_at}")
      self.io.print(f"  Due date (تاریخ سررسید): {task.due_date or '-'}")
      if task.description:
          self.io.print(f"  Description (توضیحات): {task.description}")

  def _read_task_id(self) -> int | None:
      raw = self.io.input("Task ID (شناسه یکتای تسک): ").strip()
      if not raw.isdigit():
          self.io.print("ID must be a number (شناسه باید عدد صحیح باشد).")
          return None
      return int(raw)

  def _handle_edit(self) -> None:
      self.io.print("")
      self.io.print("--- Edit Task (ویرایش تسک) ---")
      if not self._ensure_tasks_or_return():
          return

      self._print_task_list(self.service.store.tasks)
      task_id = self._read_task_id()
      if task_id is None:
          return

      task = self.service.get_task(task_id)
      if task is None:
          self.io.print("Task not found (تسکی با این شناسه یافت نشد).")
          return

      try:
          new_title = self._read_edit_field("Title (عنوان)", task.title, validate_title)
          new_description = self._read_edit_field(
              "Description (توضیحات)", task.description, lambda v: v.strip()
          )
          new_priority = self._read_edit_field(
              "Priority (اولویت)", task.priority, validate_priority
          )
          new_status = self._read_edit_field(
              "Status (وضعیت)", task.status, validate_status
          )
          new_due = self._read_edit_optional_date("Due date (تاریخ سررسید)", task.due_date)
          new_tag = self._read_edit_optional_field("Tag (تگ)", task.tag, validate_tag)

          updated = self.service.edit_task(
              task_id,
              title=new_title,
              description=new_description,
              priority=new_priority,
              status=new_status,
              due_date=new_due[0],
              clear_due_date=new_due[1],
              tag=new_tag[0],
              clear_tag=new_tag[1],
          )
          self.io.print(
              f"Task updated (تسک {updated.id} با موفقیت ویرایش شد)."
          )
      except (ValidationError, LookupError) as exc:
          self.io.print(f"Error (خطا): {exc}")

  def _read_edit_field(self, label: str, current: str, validator):
      self.io.print(f'Current {label}: "{current}"')
      prompt = f"New value for {label}, or Enter to keep: "
      while True:
          value = self.io.input(prompt)
          if not value.strip():
              return None
          try:
              return validator(value)
          except ValidationError as exc:
              self.io.print(f"Error (خطا): {exc}")

  def _read_edit_optional_field(self, label: str, current: str | None, validator):
      display = current if current else "(empty / خالی)"
      self.io.print(f'Current {label}: "{display}"')
      prompt = "New value (Enter=keep / بدون تغییر, -=clear / پاک کردن): "
      while True:
          value = self.io.input(prompt)
          if not value.strip():
              return (None, False)
          if value.strip() == "-":
              return (None, True)
          try:
              return (validator(value), False)
          except ValidationError as exc:
              self.io.print(f"Error (خطا): {exc}")

  def _read_edit_optional_date(self, label: str, current: str | None):
      display = current if current else "(خالی)"
      self.io.print(f'{label} فعلی: "{display}"')
      prompt = "Date YYYY-MM-DD (Enter=keep / بدون تغییر, -=clear / پاک کردن): "
      while True:
          value = self.io.input(prompt)
          if not value.strip():
              return (None, False)
          if value.strip() == "-":
              return (None, True)
          try:
              return (validate_due_date(value), False)
          except ValidationError as exc:
              self.io.print(f"Error (خطا): {exc}")

  def _handle_delete(self) -> None:
      self.io.print("")
      self.io.print("--- Delete Task (حذف تسک) ---")
      if not self._ensure_tasks_or_return():
          return

      self._print_task_list(self.service.store.tasks)
      task_id = self._read_task_id()
      if task_id is None:
          return

      task = self.service.get_task(task_id)
      if task is None:
          self.io.print("Task not found (تسکی با این شناسه یافت نشد).")
          return

      self.io.print("")
      self.io.print("Selected task (اطلاعات تسک انتخاب‌شده):")
      self._print_task_block(task)
      if not self._read_yes_no(
          "Confirm delete? (آیا از حذف این تسک اطمینان دارید؟ بله/خیر): "
      ):
          self.io.print("Delete cancelled (حذف لغو شد).")
          return

      try:
          self.service.delete_task(task_id)
          self.io.print(f"Task {task_id} deleted (تسک حذف شد).")
      except LookupError as exc:
          self.io.print(f"Error (خطا): {exc}")

  def _handle_import(self) -> None:
      self.io.print("")
      self.io.print("--- Import Tasks (ورودی گرفتن) ---")
      try:
          count = self.service.import_tasks()
          if count == 0:
              self.io.print(
                  "import.json is empty (فایل خالی است یا تسکی برای وارد کردن ندارد)."
              )
          else:
              self.io.print(
                  f"{count} task(s) imported (تسک با موفقیت وارد شد)."
              )
      except (StorageError, ValidationError) as exc:
          self.io.print(f"Error (خطا): {exc}")

  def _handle_export(self) -> None:
      self.io.print("")
      self.io.print("--- Export Tasks (خروجی گرفتن) ---")
      try:
          count = self.service.export_tasks()
          self.io.print(
              f"{count} task(s) saved to export.json "
              f"({count} تسک در فایل export.json ذخیره شد)."
          )
      except StorageError as exc:
          self.io.print(f"Error (خطا): {exc}")
