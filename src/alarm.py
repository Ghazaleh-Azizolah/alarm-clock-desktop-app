from datetime import datetime


class Alarm:
    def __init__(self):
        self.alarm_time = None

    def set_alarm(self, hour, minute):
        current_time = datetime.now()

        self.alarm_time = current_time.replace(
            hour=hour,
            minute=minute,
            second=0,
            microsecond=0
        )

    def is_alarm_time(self):
        if self.alarm_time is None:
            return False

        current_time = datetime.now()

        if current_time >= self.alarm_time:
            self.alarm_time = None
            return True

        return False