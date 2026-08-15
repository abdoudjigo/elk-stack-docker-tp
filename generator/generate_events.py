import json
import random
import time
import uuid
from datetime import datetime

INTERVAL = 5

LOGIN_LOG = "logs/login.log"
QUIZ_LOG = "logs/quiz.log"
COURSE_JSON = "logs/course_viewed.json"
VIDEO_JSON = "logs/video_watched.json"

STUDENTS = list(range(1, 101))
QUIZZES = [f"Q{i}" for i in range(1, 101)]
COURSES = [f"C{i:02d}" for i in range(1, 101)]


def now_iso():
    # Pas d'espace dans le timestamp -> plus simple à parser en texte (logfmt)
    return datetime.now().isoformat(timespec="seconds")


def write_login():
    event_id = str(uuid.uuid4())
    student_id = random.choice(STUDENTS)
    ts = now_iso()
    line = (f"{ts} level=INFO event_id={event_id} "
            f"event_type=LOGIN student_id={student_id}")
    with open(LOGIN_LOG, "a") as f:
        f.write(line + "\n")
    print(line)


def write_quiz():
    event_id = str(uuid.uuid4())
    student_id = random.choice(STUDENTS)
    quiz_id = random.choice(QUIZZES)
    score = random.randint(0, 20)
    ts = now_iso()
    line = (f"{ts} level=INFO event_id={event_id} "
            f"event_type=QUIZ_SUBMITTED student_id={student_id} "
            f"quiz_id={quiz_id} score={score}")
    with open(QUIZ_LOG, "a") as f:
        f.write(line + "\n")
    print(line)


def write_course_viewed():
    event = {
        "event_id": str(uuid.uuid4()),
        "event_type": "COURSE_VIEWED",
        "student_id": random.choice(STUDENTS),
        "timestamp": now_iso(),
        "course_id": random.choice(COURSES),
    }
    with open(COURSE_JSON, "a") as f:
        f.write(json.dumps(event) + "\n")
    print(event)


def write_video_watched():
    event = {
        "event_id": str(uuid.uuid4()),
        "event_type": "VIDEO_WATCHED",
        "student_id": random.choice(STUDENTS),
        "timestamp": now_iso(),
        "course_id": random.choice(COURSES),
        "duration": random.randint(30, 600),
    }
    with open(VIDEO_JSON, "a") as f:
        f.write(json.dumps(event) + "\n")
    print(event)


WRITERS = [write_login, write_quiz, write_course_viewed, write_video_watched]


def write_random_event():
    random.choice(WRITERS)()


while True:
    # Trafic irréaliste volontaire : 70% normal, 20% burst, 10% pause
    mode = random.choices(["NORMAL", "BURST", "PAUSE"], weights=[70, 20, 10], k=1)[0]

    if mode == "NORMAL":
        write_random_event()
        time.sleep(INTERVAL)

    elif mode == "BURST":
        nb = random.randint(5, 15)
        print(f"--- PIC : {nb} événements ---")
        for _ in range(nb):
            write_random_event()
            time.sleep(0.1)

    elif mode == "PAUSE":
        duree = random.randint(5, 15)
        print(f"--- PAUSE : {duree}s ---")
        time.sleep(duree)