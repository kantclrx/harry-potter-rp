"""Roll dice and print ready-to-paste lines.
  python3 tools/dice.py "label|DC"            plain d20 (new to him, or an opponent)
  python3 tools/dice.py "label|DC|l"          learned under pressure: 2d20 keep higher +3
  python3 tools/dice.py "label|DC|m"          mastered under real pressure: 2d20 keep higher +7
  python3 tools/dice.py "label|DC|l|+2 why"   one +2 for a named planted fact
  python3 tools/dice.py "label|DC|x4"         a skip: one roll per 3 days
No roll for ordinary spells or duels with pupils (story/hero.md). The result binds.
"""
import random
import sys


def parse_bonus(parts):
    """Return (bonus, why) from a '+N reason' field; clear error on bad input."""
    bonus, why = 0, ""
    for p in parts:
        if p.startswith("+"):
            bits = p[1:].split(None, 1)
            if not bits or not bits[0].isdigit():
                raise SystemExit(f"bad bonus '{p}' (write +2 and a reason, e.g. '+2 รู้จุดเหยียบ')")
            bonus, why = int(bits[0]), (bits[1].strip() if len(bits) > 1 else "")
            if bonus and not why:
                raise SystemExit(f"bonus '{p}' needs its reason (a named planted fact), e.g. '+2 รู้จุดเหยียบ'")
    if bonus > 2:
        raise SystemExit("max +2, and only for a named planted fact")
    return bonus, why


def roll(spec):
    parts = [p.strip() for p in spec.split("|")]
    if len(parts) < 2 or not parts[1].isdigit():
        raise SystemExit(f"bad roll spec (need label|DC[|m][|xN][|+2 reason]): {spec}")
    label, dc = parts[0], int(parts[1])
    for p in parts[2:]:
        if p[:1] == "x":
            if not (p[1:].isdigit() and 1 <= int(p[1:]) <= 120):
                raise SystemExit(f"bad skip count '{p}' (xN with N from 1 to 120; N = days // 3, at least 1)")
        elif p not in ("m", "l") and not p.startswith("+"):
            raise SystemExit(f"unknown field '{p}' in: {spec}")
    mastered = any(p == "m" for p in parts[2:])
    learned = any(p == "l" for p in parts[2:])
    if mastered and learned:
        raise SystemExit("'m' (mastered) and 'l' (learned) do not combine: pick one")
    skill = 7 if mastered else 3 if learned else 0
    weeks = next((int(p[1:]) for p in parts[2:] if p[:1] == "x"), 0)
    if weeks and mastered:
        raise SystemExit("'m' and 'xN' do not combine: skip training rolls are plain d20 (one per 3 days)")
    if weeks:
        bonus, _ = parse_bonus(parts[2:])
        bonus += skill
        rolls = [random.randint(1, 20) for _ in range(weeks)]
        marks = " · ".join(f"{r + bonus}" + ("✓" if r + bonus >= dc else "✗") for r in rolls)
        passed = sum(r + bonus >= dc for r in rolls)
        extra = f" (+{bonus} รวมแล้ว)" if bonus else ""
        if weeks > 6:
            return f"🎲 {label} ({weeks} รอบ รอบละ 3 วัน){extra} vs DC {dc} → ผ่าน {passed} จาก {weeks}"
        return f"🎲 {label} ({weeks} รอบ รอบละ 3 วัน){extra}: {marks} vs DC {dc} → ผ่าน {passed} จาก {weeks}"
    bonus, why = parse_bonus(parts[2:])
    if mastered or learned:
        a, b = random.randint(1, 20), random.randint(1, 20)
        nat = max(a, b)
        kind = "ของถนัด" if mastered else "วิชาที่เรียนแล้ว"
        head = f"🎲 {label} ({kind} ทอย 2 ลูก): {a} กับ {b} ใช้ {nat} +{skill}"
    else:
        nat = random.randint(1, 20)
        head = f"🎲 {label}: {nat}"
    total = nat + skill + bonus
    if bonus:
        head += f" +{bonus}" + (f" ({why})" if why else "")
    if bonus or skill:
        head += f" = {total}"
    if mastered and nat == 1:
        res = "สำเร็จ แต่เสียอะไรไปนิดหน่อย"
    else:
        res = "สำเร็จ" if total >= dc else "พลาด"
    return f"{head} vs DC {dc} {res}"


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    if not argv:
        print(__doc__)
        return 1
    if argv[0] == "--d20":
        n = int(argv[1]) if len(argv) > 1 else 1
        print(" ".join(str(random.randint(1, 20)) for _ in range(n)))
        return 0
    for spec in argv:
        print(roll(spec))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
