import subprocess
import time
from datetime import datetime


class SystemLogger:
    def __init__(self, file_name: str = "system_activity2.log"):
        self.file = open(file_name, "a", encoding="utf-8")
        self.log("Системне логування розпочато.", "INFO")

    def log(self, message: str, level: str = "INFO") -> None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        line = f"[{timestamp}] [{{level}}] {{message}}".format(
            timestamp=timestamp, level=level, message=message
        )
        self.file.write(line + "\n")
        self.file.flush()
        print(f"[{level}] {message}")

    def _get_process_list(self) -> set:
        cmd = "chcp 65001 > nul & tasklist"
        output = subprocess.check_output(
            cmd,
            shell=True,
            encoding="utf-8",
            errors="replace",
        )

        processes = set()
        for line in output.splitlines():
            line = line.strip()
            if not line:
                continue

            if line.lower().startswith("image name") or "===" in line:
                continue

            parts = line.split()
            if parts:
                processes.add(parts[0])

        return processes

    def track_opened_apps(self, interval: int = 3) -> None:
        prev_list: set = set()
        while True:
            current_list = self._get_process_list()

            new_apps = current_list - prev_list
            closed_apps = prev_list - current_list

            for app in sorted(new_apps):
                self.log(f"Запущено новий процес: {app}", "INFO")
            for app in sorted(closed_apps):
                self.log(f"Закрито процес: {app}", "WARNING")

            prev_list = current_list
            time.sleep(interval)

    def close(self) -> None:
        self.log("Логування завершено.", "INFO")
        self.file.close()


if __name__ == "__main__":
    logger = SystemLogger()
    try:
        logger.track_opened_apps()
    except KeyboardInterrupt:
        logger.close()
