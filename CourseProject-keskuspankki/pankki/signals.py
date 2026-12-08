from django.dispatch import receiver
from django.contrib.auth.signals import user_logged_in, user_logged_out, user_login_failed
import logging

logger = logging.getLogger('pankki.auth')


@receiver(user_logged_in)
def log_login_successful(sender, request, user, **kwargs):
    logger.info(f'login_successful for user_id={user.pk}')


@receiver(user_logged_out)
def log_logout_successful(sender, request, user, **kwargs):
    if user is not None:
        logger.info(f'logout_successful for user_id={user.pk}')
    else:
        logger.info('logout_successful')


@receiver(user_login_failed) # Fix for flaw A09
def log_login_failed(sender, credentials, request, **kwargs):
    logger.warning("login_failed")
