from django.contrib import admin
from rp_app import models

# Register your models here.
class FruedList(admin.ModelAdmin):
    list_display = ['id','reported_at','reporter_name', 'account_identifier', 'platform', 'description','evidence']
    
admin.site.register(models.FraudReport, FruedList)