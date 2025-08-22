from datetime import date, timedelta

import requests

from events.models import Event

from .models import SyncResult

API_URL = "https://events.k3scluster.tech/api/events/"


def sync_events(target_date: date = None, all_events: bool = False) -> SyncResult:
    if all_events:
        url = API_URL
        target_date = None
    else:
        if target_date is None:
            target_date = date.today() - timedelta(days=1)
        url = f"{API_URL}?changed_at={target_date}"

    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    new_count, updated_count = 0, 0

    for item in data:
        obj, created = Event.objects.update_or_create(
            id=item["id"],
            defaults={
                "title": item["title"],
                "description": item.get("description", ""),
                "start_time": item.get("start_time"),
                "end_time": item.get("end_time"),
            },
        )
        if created:
            new_count += 1
        else:
            updated_count += 1

    sync_result = SyncResult.objects.create(
        date=target_date or date.today(),
        new_events=new_count,
        updated_events=updated_count,
    )
    return sync_result
