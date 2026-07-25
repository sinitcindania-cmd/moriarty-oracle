

import os, random, sys, time

is_idle = "idlelib" in str(sys.modules)
shell = sys.stdout.shell if is_idle else None


def cp(txt, style="stdout", end="\n"):
    if is_idle:
        shell.write(txt + end, style)
    else:
        cfg = {
            "stdout": "0",
            "ERROR": "91",
            "STRING": "92",
            "KEYWORD": "93",
            "DEFINITION": "96",
        }
        print(f"\033[{cfg.get(style, '0')}m{txt}\033[0m", end=end)


def cls():
    print("\n" * 40) if is_idle else os.system("cls" if os.name == "nt" else "clear")


while True:
    cls()
    print("=" * 60)
    cp("       ОРАКУЛ ПРИНЯТИЯ РЕШЕНИЙ 'МОРИАРТИ' v2.4       ", "DEFINITION")
    print("=" * 60)

    try:
        rounds = int(input("\n[СТАРТ] Введите планируемое количество ходов: "))
    except:
        rounds = 10

    t, p, m_sc, p_sc, revenge = 50, 50, 0, 0, False
    p_betrayals_count = 0  # Счетчик предательств игрока

    for r in range(1, rounds + 1):
        cls()
        # БЛОК 1: СТАТУС СИСТЕМЫ
        print("┌" + "─" * 58 + "┐")
        print(f"│ ТЕКУЩИЙ ЭТАП: {r} из {rounds}".ljust(59) + "│")
        print("├" + "─" * 58 + "┤")
        print(f"│ [МОНИТОР] Доверие Мориарти (T): {t}".ljust(59) + "│")
        print(f"│ [МОНИТОР] Шанс кары Мориарти (P): {100 if revenge else p}%".ljust(59) + "│")
        print("├" + "─" * 58 + "┤")
        print(f"│ [СЧЕТ]    Мориарти: {m_sc}".ljust(59) + "│")
        print(f"│ [СЧЕТ]    Игрок: {p_sc}".ljust(59) + "│")
        print("└" + "─" * 58 + "┘")

        # БЛОК 2: ВВОД ДАННЫХ
        print("\n[ВВОД ДЕЙСТВИЯ ИГРОКА]")
        cp("  1 — ДОВЕРИЕ (Игрок сыграл честно)", "STRING")
        cp("  2 — ПРЕДАТЕЛЬСТВО (Игрок совершил обман)", "ERROR")
        
        act = ""
        while act not in ["1", "2"]:
            act = input("\nВаш выбор (1 или 2): ").strip()
        p_act = "ДОВЕРИЕ" if act == "1" else "ПРЕДАТЕЛЬСТВО"

        if p_act == "ПРЕДАТЕЛЬСТВО":
            p_betrayals_count += 1  # Фиксируем обман

        # Расчет ответа Мориарти
        curr_p = 100 if revenge else p
        m_act = "ПРЕДАТЕЛЬСТВО" if random.randint(1, 100) <= curr_p else "ДОВЕРИЕ"
        m_style = "ERROR" if m_act == "ПРЕДАТЕЛЬСТВО" else "STRING"

        # Матрица исходов
        matrix = {
            ("ДОВЕРИЕ", "ДОВЕРИЕ"): (5, 5, "Взаимное Доверие. Максимальная синергия сторон."),
            ("ПРЕДАТЕЛЬСТВО", "ДОВЕРИЕ"): (0, 10, "Игрок совершил Предательство и забрал куш."),
            ("ДОВЕРИЕ", "ПРЕДАТЕЛЬСТВО"): (10, 0, "Мориарти выбрал Предательство и нанес упреждающий удар."),
            ("ПРЕДАТЕЛЬСТВО", "ПРЕДАТЕЛЬСТВО"): (1, 1, "Взаимное Предательство. Ресурсы заблокированы."),
        }
        m_pts, p_pts, cmt = matrix[(p_act, m_act)]
        m_sc, p_sc = m_sc + m_pts, p_sc + p_pts

        # Анализ шага и триггеры капканов
        ikarus = False
        if p_act == "ПРЕДАТЕЛЬСТВО":
            if r == rounds - 1:
                revenge = True
            if t >= 90:
                ikarus = True
                t, p = 50, 50
            else:
                t = max(0, t - 30)
                p = 100 if t <= 10 else min(100, p + 30)
        else:
            t = min(100, t + (5 if (t == 50 and p == 50) else 10))
            p = 100 if t <= 10 else max(5, p - 10)

        # БЛОК 3: РЕЗУЛЬТАТ АНАЛИЗА
        cls()
        print("=" * 60)
        cp(f"              РЕЗУЛЬТАТЫ ЭТАПА № {r}              ", "DEFINITION")
        print("=" * 60)
        
        print(" ХОД ИГРОКА:       [ ", end="")
        cp(p_act, "STRING" if p_act == "ДОВЕРИЕ" else "ERROR", end="")
        print(" ]")
        
        print(" ХОД МОРИАРТИ:     [ ", end="")
        cp(m_act, m_style, end="")
        print(" ]")
        print("-" * 60)
        
        print(f" СУТЬ ИСХОДА:      {cmt}")
        print(f" УСПЕХ МОРИАРТИ:   ", end="")
        cp(f"+{m_pts}", "DEFINITION")
        print(f" УСПЕХ ИГРОКА:     ", end="")
        cp(f"+{p_pts}", "KEYWORD")
        print("-" * 60)
        
        # Вывод критических алертов
        if revenge:
            cp(" ⚠️  [КАПКАН ЗАХЛОПНУЛСЯ]: Предательство на предпоследнем ходу!", "ERROR")
            cp("     На финальном этапе Мориарти выберет ПРЕДАТЕЛЬСТВО.", "ERROR")
            print("-" * 60)
        elif ikarus:
            cp(" 💥 [ПРОТОКОЛ ИКАРА]: Удар на пике доверия. Сброс ползунков до 50/50.", "KEYWORD")
            print("-" * 60)
        elif t <= 10:
            cp(" 🛑 [РЕЖИМ ВЫЖИГАНИЯ]: Доверие на нулю. Включена 100% авто-атака.", "ERROR")
            print("-" * 60)
            
        print("[ПРОГНОЗ НА СЛЕДУЮЩИЙ ШАГ]")
        print(f" -> Будущее Доверие Мориарти (T): {t}")
        print(f" -> Будущий Шанс кары Мориарти (P): {100 if revenge else p}%")
        print("=" * 60)
        
        # НОВЫЙ ТРИГГЕР: Проверка на бессмысленное выжигание
        if r > (rounds / 2) and p_betrayals_count > (rounds / 2) and t < 10:
            print("\n" * 2)
            print("!" * 60)
            cp("                   А СМЫСЛ ТАКОЙ ПАРТИИ?                  ", "ERROR")
            print("!" * 60)
            cp("\n Мориарти заблокировал терминал. Дальнейший анализ не имеет математической ценности.", "ERROR")
            input("\nНажмите Enter, чтобы перейти к итогам прерванной сессии...")
            break  # Выходим из цикла раундов досрочно
        
        input("\nНажмите Enter для перехода к следующему этапу...")

    # БЛОК 4: ФИНАЛ СЕССИИ
    cls()
    print("=" * 60)
    cp("                АНАЛИЗ ЗАВЕРШЕНИЯ СДЕЛКИ                ", "DEFINITION")
    print("=" * 60)
    print(f" Финальный счет Мориарти: [ {m_sc} ]")
    print(f" Финальный счет Игрока:    [ {p_sc} ]")
    print("-" * 60)
    
    if m_sc > p_sc:
        cp(" 🏆 ВЕРДИКТ: СТРАТЕГИЧЕСКОЕ ПРЕВОСХОДСТВО МОРИАРТИ!", "STRING")
    elif p_sc > m_sc:
        cp(" 📉 ВЕРДИКТ: ИГРОК В ПЛЮСЕ. Система зафиксировала избыточные потери ресурсов.", "ERROR")
    else:
        print(" 🤝 ВЕРДИКТ: ПАРИТЕТ СИЛ. Сделка закрыта на равных условиях.")
        
    print("-" * 60)
    print(f" Конечный статус Доверия Мориарти: {t}%")
    print(f" Конечный статус Защиты Мориарти (P): {100 if revenge else p}%")
    print("=" * 60)

    res = input("\nЗапустить новый анализ?\n1 — Да, новая сессия\n2 — Нет, закрыть Оракул\nВаш выбор: ").strip()
    if res != "1":
        cls()
        cp("\nОракул закрывается. Процесс завершен...", "DEFINITION")
        time.sleep(1.2)
        sys.exit()
