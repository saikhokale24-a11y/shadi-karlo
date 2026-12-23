from django.contrib import admin
from .models import Profile, Interest, Favourite


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'gender',
        'age',
        'city',
        'religion',
        'is_verified'
    )

    list_filter = ('gender', 'religion', 'is_verified')

    search_fields = ('user__username', 'city', 'education')


@admin.register(Interest)
class InterestAdmin(admin.ModelAdmin):

    list_display = ('sender', 'receiver', 'status', 'created_at')

    list_filter = ('status',)


admin.site.register(Favourite)
