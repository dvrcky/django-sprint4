from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('blog', '0006_comment_post_image'),
    ]

    operations = [
        migrations.AlterField(
            model_name='post',
            name='pub_date',
            field=models.DateTimeField(
                blank=True,
                help_text='Если установить дату и время в будущем — '
                          'можно делать отложенные публикации.',
                verbose_name='Дата и время публикации',
            ),
        ),
    ]
