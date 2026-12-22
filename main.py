"""
Gptbek AI — boshlang'ich terminal yordamchisi.
Hozircha oddiy qoidalar asosida ishlaydi; keyingi bosqichda AI API va
haqiqiy eslatmalarni ulashimiz mumkin.
"""

from datetime import datetime

TASKS = []


def show_help():
    print("""
Buyruqlar:
  /help   — yordam
  /tasks  — rejalashtirilgan vazifalarni ko'rish
  /exit   — dasturdan chiqish

Yoki oddiy tilda yozing:
  python, kod, xato       — dasturlash bo'yicha yordam
  video, capcut, montaj   — video montaj bo'yicha yordam
  qidir, ma'lumot         — ma'lumot topish bo'yicha yo'l-yo'riq
  reja, eslatma, vazifa   — vazifa qo'shish
""")


def show_tasks():
    if not TASKS:
        print("Hozircha vazifalar yo'q.")
        return

    print("\nVazifalaringiz:")
    for number, task in enumerate(TASKS, start=1):
        print(f"{number}. {task}")


def add_task():
    task = input("Qanday vazifani eslab qolay? ").strip()
    if task:
        TASKS.append(task)
        print("Vazifa joriy seans ro'yxatiga qo'shildi. ✅")
        print("Eslatma: dastur yopilsa, hozircha bu ro'yxat saqlanmaydi.")
    else:
        print("Vazifa kiritilmadi.")


def answer(message):
    text = message.lower()

    if any(word in text for word in ("python", "kod", "xato", "dastur", "bot")):
        print("💻 Dasturlash rejimi: savolingizni yoki kodingizni yuboring.")
        print("Men kodni tushuntirish, xatoni topish va bosqichma-bosqich yozishda yordam beraman.")
    elif any(word in text for word in ("video", "capcut", "montaj", "tahrir")):
        print("🎬 Video montaj rejimi: video g'oyasi, ssenariy yoki CapCut bo'yicha savolingizni yozing.")
    elif any(word in text for word in ("qidir", "ma'lumot", "malumot", "izla")):
        print("🔎 Ma'lumot rejimi: nimani bilmoqchisiz? Mavzuni aniqroq yozing.")
        print("Hozirgi versiya internetdan avtomatik qidirmaydi.")
    elif any(word in text for word in ("reja", "eslatma", "vazifa", "unutma")):
        add_task()
    elif text in ("salom", "assalomu alaykum", "hello"):
        print("Va alaykum assalom! Men Gptbek AI. Qanday yordam beray? 😊")
    else:
        print("Tushundim. Bu boshlang'ich versiyada hali barcha imkoniyatlar ulanmagan.")
        print(" /help buyrug'i orqali nimalar qila olishimni ko'ring.")


def main():
    print("=" * 42)
    print("        GPTBEK AI — sizning yordamchingiz")
    print("=" * 42)
    print("Salom! Men bilan o'zbek tilida suhbatlashing.")
    show_help()

    while True:
        try:
            message = input("\nSiz: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGptbek AI yakunlandi. Xayr! 👋")
            break

        if not message:
            continue
        if message.lower() == "/exit":
            print("Gptbek AI yakunlandi. Xayr! 👋")
            break
        if message.lower() == "/help":
            show_help()
        elif message.lower() == "/tasks":
            show_tasks()
        else:
            answer(message)


if __name__ == "__main__":
    main()
