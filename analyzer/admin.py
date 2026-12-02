from django.contrib import admin
from .models import AnalyzeDataSetModel


@admin.register(AnalyzeDataSetModel)
class AnalyzeDataSetAdmin(admin.ModelAdmin):
    list_display = ("name", "uploaded_at", "row_quantity", "column_quantity")
