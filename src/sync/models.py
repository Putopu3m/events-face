from django.db import models


class SyncResult(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    date = models.DateField()
    new_events = models.PositiveIntegerField(default=0)
    updated_events = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"Sync {self.date}: +{self.new_events} / ~{self.updated_events}"
