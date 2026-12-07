import xml.etree.ElementTree as ET

from goblin import LEVELS, THEMES, render


def payload(active):
    weeks = [
        {"contributionDays": [{"weekday": d, "contributionLevel": LEVELS[active.get((w, d), 0)]} for d in range(7)]}
        for w in range(53)
    ]
    return {"data": {"user": {"contributionsCollection": {"contributionCalendar": {"weeks": weeks}}}}}


for active in ({}, {(0, 0): 1}, {(3, 2): 4, (3, 5): 2, (52, 6): 3}):
    root = ET.fromstring(render(payload(active), THEMES["goblin.svg"]))
    days = [e for e in root.iter() if e.get("class") == "day"]
    assert len(days) == 53 * 7
    assert sum(e.get("data-stolen") == "1" for e in days) == len(active)
    coins = [e for e in root.iter() if e.get("class") == "coin"]
    green = {(e.get("x"), e.get("y")) for e in days if e.get("data-stolen")}
    assert coins
    assert all((str(int(float(e.get("cx")) - 5)), str(int(float(e.get("cy")) - 5))) not in green for e in coins)
    for e in root.iter():
        if e.get("keyTimes"):
            times = [float(t) for t in e.get("keyTimes").split(";")]
            assert times == sorted(times) and times[0] == 0 and times[-1] <= 1
            assert len(times) == len(e.get("values").split(";"))

print("ok")
