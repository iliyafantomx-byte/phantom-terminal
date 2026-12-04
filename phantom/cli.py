import argparse
import sys
from .tasks import add_task, list_tasks, complete_task, remove_task

def main():
    parser = argparse.ArgumentParser(description="👻 Phantom Terminal - CLI Task Manager")
    subparsers = parser.add_subparsers(dest="command", help="دستورات موجود")

    # دستور add
    parser_add = subparsers.add_parser("add", help="اضافه کردن کار جدید")
    parser_add.add_argument("title", type=str, help="عنوان کار")

    # دستور list
    subparsers.add_parser("list", help="نمایش لیست کارها")

    # دستور done
    parser_done = subparsers.add_parser("done", help="تیک زدن کار")
    parser_done.add_argument("id", type=int, help="شماره کار")

    # دستور remove
    parser_remove = subparsers.add_parser("remove", help="حذف کار")
    parser_remove.add_argument("id", type=int, help="شماره کار")

    args = parser.parse_args()

    if args.command == "add":
        task = add_task(args.title)
        print(f"✅ کار '{task['title']}' با شماره {task['id']} اضافه شد.")
    elif args.command == "list":
        tasks = list_tasks()
        if not tasks:
            print("📭 لیست کارها خالیه.")
            return
        for t in tasks:
            status = "✅" if t["done"] else "⬜"
            print(f"{status} [{t['id']}] {t['title']}")
    elif args.command == "done":
        if complete_task(args.id):
            print(f"🎉 کار {args.id} انجام شد.")
        else:
            print(f"❌ کار با شماره {args.id} پیدا نشد.")
    elif args.command == "remove":
        if remove_task(args.id):
            print(f"🗑️ کار {args.id} حذف شد.")
        else:
            print(f"❌ کار با شماره {args.id} پیدا نشد.")
    else:
        parser.print_help()

# این بخش برای وقتیه که فایل مستقیم اجرا بشه
if __name__ == "__main__":
    main()

# این تابع برای وقتیه که برنامه نصب میشه و دستور phantom صدا زده میشه
def run():
    main()
