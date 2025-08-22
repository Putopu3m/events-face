from datetime import datetime

from django.core.management.base import BaseCommand

from sync.services import sync_events


class Command(BaseCommand):
    help = "Синхронизация ивентов с events-provider"

    def add_arguments(self, parser):
        parser.add_argument(
            "--date",
            type=str,
            help="Дата в формате YYYY-MM-DD. Если не указана — берется вчера.",
        )
        parser.add_argument(
            "--all",
            action="store_true",
            help="Синхронизировать все ивенты",
        )

    def handle(self, *args, **options):
        date_str = options.get("date")
        all_flag = options.get("all")

        target_date = None

        if date_str:
            try:
                target_date = datetime.strptime(date_str, "%Y-%m-%d").date()
            except ValueError:
                self.stdout.write(
                    self.style.ERROR("Неверный формат даты. Используйте YYYY-MM-DD")
                )
                return

        result = sync_events(target_date=target_date, all_events=all_flag)

        self.stdout.write(
            self.style.SUCCESS(
                f"Синхронизация завершена: {result.new_events} новых, {result.updated_events} обновленных (дата {result.date})"
            )
        )
