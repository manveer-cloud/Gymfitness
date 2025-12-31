from django.contrib import admin
from .models import Member,Trainer,Session,Payment
# Register your models here.
# admin.site.register(Plan)
# admin.site.register(payment)

admin.site.register(Member)
admin.site.register(Trainer)
admin.site.register(Session)
admin.site.register(Payment)

