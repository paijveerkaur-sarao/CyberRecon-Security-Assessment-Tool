from datetime import datetime


def write_log(message):

    now = datetime.now()

    with open("logs/activity.log", "a") as file:

        file.write(
            f"[{now.strftime('%d-%m-%Y %H:%M:%S')}] {message}\n"
        )

    print(f"[LOG] {message}")
