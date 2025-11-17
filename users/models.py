from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


class User(AbstractUser):
    """
    Custom User model extending Django's AbstractUser.
    Can be extended with additional fields as needed.
    """
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'users'
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    def __str__(self):
        return self.username


class Wallet(models.Model):
    """
    Wallet model to manage user balances.
    Each user has one wallet with a balance.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='wallet')
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'wallets'
        verbose_name = 'Wallet'
        verbose_name_plural = 'Wallets'

    def __str__(self):
        return f"{self.user.username}'s Wallet - Balance: ${self.balance}"

    def add_funds(self, amount):
        """Add funds to the wallet"""
        if amount > 0:
            self.balance += amount
            self.save()
            return True
        return False

    def deduct_funds(self, amount):
        """Deduct funds from the wallet if sufficient balance exists"""
        if amount > 0 and self.balance >= amount:
            self.balance -= amount
            self.save()
            return True
        return False


@receiver(post_save, sender=User)
def create_user_wallet(sender, instance, created, **kwargs):
    """
    Automatically create a wallet when a new user is created
    """
    if created:
        Wallet.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_wallet(sender, instance, **kwargs):
    """
    Save the wallet when user is saved
    """
    if hasattr(instance, 'wallet'):
        instance.wallet.save()
