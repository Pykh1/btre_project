from django.contrib import admin

from contacts.models import Contact

# Register your models he
class ContactAdmin(admin.ModelAdmin):
    list_display=('id','name','listings','email','contact_date')
    list_display_links=('id','name')
    search_fields=('name','email','listings')
    list_per_page=24



admin.site.register(Contact,ContactAdmin)
