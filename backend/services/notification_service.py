import json
from datetime import datetime
from pathlib import Path


class NotificationService:
    def __init__(
        self,
        notification_file: str = "data/reports/notifications.json"
    ):
        self.notification_file = Path(notification_file)

        self.notification_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if not self.notification_file.exists():
            self.notification_file.write_text(
                json.dumps([], indent=2)
            )

    def _load(self) -> list:
        try:
            with open(self.notification_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []

    def _save(self, notifications: list) -> None:
        with open(
            self.notification_file,
            "w",
            encoding="utf-8"
        ) as f:
            json.dump(
                notifications,
                f,
                indent=2,
                ensure_ascii=False
            )

    def create_notification(
        self,
        title: str,
        message: str,
        severity: str = "info"
    ) -> dict:

        notifications = self._load()

        notification = {
            "id": len(notifications) + 1,
            "title": title,
            "message": message,
            "severity": severity,
            "timestamp": datetime.utcnow().isoformat()
        }

        notifications.append(notification)

        self._save(notifications)

        return notification

    def get_notifications(self) -> list:
        return self._load()

    def clear_notifications(self) -> dict:
        self._save([])
        return {"status": "cleared"}

    def create_risk_alert(
        self,
        risk_type: str,
        location: str,
        risk_score: float
    ) -> dict:

        if risk_score >= 80:
            severity = "critical"
        elif risk_score >= 60:
            severity = "high"
        elif risk_score >= 40:
            severity = "medium"
        else:
            severity = "low"

        return self.create_notification(
            title=f"{risk_type.title()} Alert",
            message=(
                f"{location} has a "
                f"{risk_type} risk score of {round(risk_score, 2)}"
            ),
            severity=severity
        )