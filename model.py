from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):

    GENDER_CHOICES = [
        ('Male', 'Boy'),
        ('Female', 'Girl'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    age = models.PositiveIntegerField()
    height = models.CharField(max_length=20, blank=True)
    religion = models.CharField(max_length=100, blank=True)
    community = models.CharField(max_length=100, blank=True)
    education = models.CharField(max_length=150, blank=True)
    occupation = models.CharField(max_length=150, blank=True)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100, blank=True)
    income = models.CharField(max_length=100, blank=True)
    about = models.TextField(blank=True)

    photo = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True
    )

    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username


class Interest(models.Model):

    sender = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='sent_interests'
    )

    receiver = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='received_interests'
    )

    status = models.CharField(
        max_length=20,
        choices=[
            ('Pending', 'Pending'),
            ('Accepted', 'Accepted'),
            ('Rejected', 'Rejected'),
        ],
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['sender', 'receiver'],
                name='unique_interest'
            )
        ]

    def __str__(self):
        return f'{self.sender} -> {self.receiver}'


class Favourite(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='favourites'
    )

    favourite_user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='favourited_by'
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'favourite_user'],
                name='unique_favourite'
            )
