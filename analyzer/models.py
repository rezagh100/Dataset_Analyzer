from django.db import models


class AnalyzeDataSetModel(models.Model):
    name = models.CharField(max_length=255)
    csv_file = models.FileField(upload_to="datasets/")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    row_quantity = models.PositiveIntegerField(default=0)
    column_quantity = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name
