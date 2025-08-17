from django.contrib import admin
from .models import Proxy, Account, Campaign, Run

@admin.register(Proxy)
class ProxyAdmin(admin.ModelAdmin):
    list_display = ('name','host','port','scheme','geo','is_active')

@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ('label','username','website','status','proxy')
    search_fields = ('label','username')

@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ('name','website','is_active','schedule_cron')

@admin.register(Run)
class RunAdmin(admin.ModelAdmin):
    list_display = ('id','campaign','account','status','started_at','finished_at')
