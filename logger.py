import time

timeline = []


def log_event(stage):

    timeline.append({
        "time": time.strftime("%H:%M:%S"),
        "stage": stage
    })


def get_timeline():

    return timeline


def clear_timeline():

    timeline.clear()