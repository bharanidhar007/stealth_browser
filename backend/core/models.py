from django.db import models

class Proxy(models.Model):
    name = models.CharField(max_length=120, blank=True)
    scheme = models.CharField(max_length=10, default='http')  # http or socks5
    host = models.CharField(max_length=255)
    port = models.IntegerField()
    username = models.CharField(max_length=255, blank=True)
    password = models.CharField(max_length=255, blank=True)
    geo = models.CharField(max_length=64, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name or self.host}:{self.port}"

class Account(models.Model):
    label = models.CharField(max_length=120)
    username = models.CharField(max_length=255)
    password = models.CharField(max_length=255)
    cookies_json = models.JSONField(blank=True, null=True)
    profile_dir = models.CharField(max_length=255, blank=True)
    proxy = models.ForeignKey(Proxy, null=True, on_delete=models.SET_NULL)
    website = models.CharField(max_length=64, blank=True)
    status = models.CharField(max_length=32, default='idle')

    def __str__(self):
        return self.label

class Campaign(models.Model):
    name = models.CharField(max_length=120)
    website = models.CharField(max_length=64)
    payload = models.JSONField(default=dict)
    schedule_cron = models.CharField(max_length=120, blank=True)
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class Run(models.Model):
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE)
    account = models.ForeignKey(Account, on_delete=models.CASCADE)
    started_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, default='pending')
    log = models.TextField(blank=True)
    metrics = models.JSONField(default=dict)
