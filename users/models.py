from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """
    Custom user model extending Django's built-in AbstractUser.
    Fields: first_name, last_name, email, password, username
    (first_name, last_name, email, password are inherited from AbstractUser)
    """
    class Meta:
        app_label = 'users'
        db_table = 'users_user'

    def __str__(self):
        return f"{self.username} ({self.email})"


class Post(models.Model):
    """
    Post model with a model-level (not DB-level) foreign key to User.
    user_id stores the User's PK as a plain integer — no DB constraint.
    """
    # Model-level relationship: store user's PK as an integer (no DB FK constraint)
    user_id = models.IntegerField(help_text="ID of the user who created this post")
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        app_label = 'users'
        db_table = 'users_post'
        ordering = ['-created_at']

    def get_user(self):
        """Manually fetch the related User object."""
        try:
            return User.objects.get(pk=self.user_id)
        except User.DoesNotExist:
            return None

    def __str__(self):
        return f"Post by user_id={self.user_id} at {self.created_at:%Y-%m-%d %H:%M}"
