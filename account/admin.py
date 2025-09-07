from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Account, Lege

class AccountAdmin(UserAdmin):
    list_display = ('email', 'username', 'is_admin', 'is_staff')
    search_fields = ('email', 'username')
    readonly_fields = ('date_joined', 'last_login')

    ordering = ('email',)
    filter_horizontal = ()
    list_filter = ()
    fieldsets = ()

admin.site.register(Account, AccountAdmin)

@admin.register(Lege)
class LegeAdmin(admin.ModelAdmin):
    list_display = ('denumire', 'data_intrarii_in_vigoare', 'autoritate_emitenta', 'adoptat_de', 'domeniu')
    list_filter = ('adoptat_de', 'autoritate_emitenta')
    search_fields = ('denumire', 'continut', 'uat')