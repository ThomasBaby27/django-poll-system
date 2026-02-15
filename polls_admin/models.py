from django.db import models
from django.conf import settings
from django.utils import timezone

# this model for the polling stystem
class Poll(models.Model):
    question = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)
    expiry_date = models.DateTimeField(null=True, blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question

    def deactivate_if_expired(self):
        """Deactivate poll if expired"""
        if self.expiry_date and self.expiry_date < timezone.now() and self.is_active:
            self.is_active = False
            self.save()


# this model for the adding the option in polling system
class Option(models.Model):
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name='options')
    text = models.CharField(max_length=255)
    votes = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.text
    
    
# this model for the storing the details of voting in the user side
class Vote(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE)
    option = models.ForeignKey(Option, on_delete=models.CASCADE)
    voted_at = models.DateTimeField(default=timezone.now)


    class Meta:
        unique_together = ('user', 'poll')  

    def __str__(self):
        return f"{self.user.username} voted {self.option.text}"
