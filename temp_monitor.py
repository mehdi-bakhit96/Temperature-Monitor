import csv
import logging
import os
from datetime import datetime
from typing import Any, Dict, Optional, Tuple

# تنظیمات لاگر برای ثبت وقایع در ترمینال
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)


class TemperatureMonitor:
    """سیستم پایش، اعتبارسنجی و ثبت دمای محیطی به همراه سیستم تعیین وضعیت هشدار."""

    def __init__(
        self,
        csv_filepath: str = "temperature_log.csv",
        min_valid_temp: float = -40.0,
        max_valid_temp: float = 80.0,
        warning_low: float = 15.0,
        warning_high: float = 30.0,
        critical_low: float = 5.0,
        critical_high: float = 45.0,
    ) -> None:
        self.csv_filepath = csv_filepath
        self.min_valid_temp = min_valid_temp
        self.max_valid_temp = max_valid_temp
        self.warning_low = warning_low
        self.warning_high = warning_high
        self.critical_low = critical_low
        self.critical_high = critical_high

        # اصلاح هدر جهت سازگاری و جلوگیری از مشکلات پارسینگ در ویرایشگرها
        self.headers = [
            "Timestamp",
            "Location",
            "Temperature (C)",
            "Status",
            "Message",
        ]

        self._initialize_csv()

    def _initialize_csv(self) -> None:
        """ایجاد فایل CSV با هدرهای مشخص شده در صورت عدم وجود."""
        if not os.path.exists(self.csv_filepath):
            try:
                with open(self.csv_filepath, "w", newline="", encoding="utf-8-sig") as file:
                    writer = csv.writer(file)
                    writer.writerow(self.headers)
                logging.info("CSV file created: %s", self.csv_filepath)
            except OSError as exc:
                logging.error("Failed to create CSV file: %s", exc)

    def validate_temperature(self, temp: float) -> bool:
        """اعتبارسنجی دما جهت اطمینان از قرارگیری در بازه فیزیکی معتبر سنسور."""
        return self.min_valid_temp <= temp <= self.max_valid_temp

    def evaluate_status(self, temp: float) -> Tuple[str, str]:
        """تعیین وضعیت دما و تولید پیام هشدار متناسب با محدوده‌های تنظیم‌شده."""
        if temp >= self.critical_high:
            return (
                "CRITICAL_HIGH",
                f"Danger! Temperature is extremely high (>= {self.critical_high}C)",
            )
        if temp <= self.critical_low:
            return (
                "CRITICAL_LOW",
                f"Danger! Temperature is extremely low (<= {self.critical_low}C)",
            )
        if temp >= self.warning_high:
            return (
                "WARNING_HIGH",
                f"Alert: High temperature detected (>= {self.warning_high}C)",
            )
        if temp <= self.warning_low:
            return (
                "WARNING_LOW",
                f"Alert: Low temperature detected (<= {self.warning_low}C)",
            )
        return "NORMAL", "Temperature is within the safe range."

    def log_temperature(self, location: str, temp_value: float) -> Optional[Dict[str, Any]]:
        """ثبت دما در فایل CSV پس از اعتبارسنجی و تعیین وضعیت هشدار."""
        if not self.validate_temperature(temp_value):
            logging.warning(
                "Invalid temperature for '%s': %.2fC is outside valid range (%.1f to %.1f).",
                location,
                temp_value,
                self.min_valid_temp,
                self.max_valid_temp,
            )
            return None

        status, message = self.evaluate_status(temp_value)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        record = {
            "Timestamp": timestamp,
            "Location": location.strip(),
            "Temperature (C)": round(temp_value, 2),
            "Status": status,
            "Message": message,
        }

        try:
            with open(self.csv_filepath, "a", newline="", encoding="utf-8-sig") as file:
                writer = csv.DictWriter(file, fieldnames=self.headers)
                writer.writerow(record)

            if "CRITICAL" in status:
                logging.error("[%s] %s: %.2fC - %s", status, location, temp_value, message)
            elif "WARNING" in status:
                logging.warning("[%s] %s: %.2fC - %s", status, location, temp_value, message)
            else:
                logging.info("[%s] %s: %.2fC - %s", status, location, temp_value, message)

            return record
        except OSError as exc:
            logging.error("Failed to write to CSV file: %s", exc)
            return None


if __name__ == "__main__":
    # راه‌اندازی با مقادیر نمونه برای تست عملکرد
    monitor = TemperatureMonitor(
        csv_filepath="office_temp_log.csv",
        warning_low=18.0,
        warning_high=28.0,
        critical_low=10.0,
        critical_high=40.0,
    )

    test_data = [
        ("Server Room", 24.5),
        ("Server Room", 29.0),
        ("Cold Room", 4.2),
        ("Outdoor Yard", 45.1),
        ("Lab Room B", 95.0),
        ("Office A", 17.5),
    ]

    for loc, temp in test_data:
        monitor.log_temperature(loc, temp)
