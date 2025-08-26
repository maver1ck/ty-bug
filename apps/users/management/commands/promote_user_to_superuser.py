from django.core.management.base import BaseCommand, CommandError
from apps.users.models import CustomUser


class Command(BaseCommand):
    help = 'Promote a user to superuser status'

    def add_arguments(self, parser):
        parser.add_argument('username', type=str, help='Username of the user to promote')

    def handle(self, *args, **options):
        username = options['username']

        try:
            user = CustomUser.objects.get(username=username)
        except CustomUser.DoesNotExist:
            raise CommandError(f"No user with username/email {username} found!") from None
        user.is_superuser = True
        user.is_staff = True
        user.save()

        self.stdout.write(
            self.style.SUCCESS(f'Successfully promoted "{username}" to superuser')
        )