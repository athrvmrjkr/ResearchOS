from datetime import datetime


# 🧠 In-memory standby storage (later DB/JSON)
standby_store = {}


def get_time_slots(config):
    start = config["start_hour"]
    end = config["end_hour"]
    count = config["papers_per_day"]

    total_hours = end - start
    interval = total_hours // count

    slots = []

    for i in range(count):
        slot_time = start + (i * interval)
        slots.append(slot_time)

    return slots


def get_current_slot(slots):
    current_hour = datetime.now().hour

    for slot in slots:
        if current_hour <= slot:
            return slot

    return slots[-1]


def update_standby(slot, papers):
    """
    Store best paper for that slot
    """
    best_paper = papers[0]  # already ranked by LLM

    if slot not in standby_store:
        standby_store[slot] = best_paper
    else:
        # Replace if new paper is different (basic logic for now)
        if standby_store[slot]["title"] != best_paper["title"]:
            standby_store[slot] = best_paper

    return standby_store[slot]


def get_standby(slot):
    return standby_store.get(slot, None)