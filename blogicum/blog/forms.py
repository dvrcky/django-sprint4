from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.utils import timezone

from .models import Comment, Post

User = get_user_model()


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = (
            'title', 'text', 'pub_date', 'category', 'location', 'image',
        )
        widgets = {
            'pub_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M',
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['pub_date'].input_formats = (
            '%Y-%m-%dT%H:%M',
            '%Y-%m-%d %H:%M:%S',
            '%Y-%m-%d %H:%M',
            '%Y-%m-%d',
        )

    def clean_pub_date(self):
        pub_date = self.cleaned_data.get('pub_date')
        if not pub_date:
            return timezone.now()
        current = timezone.now().replace(second=0, microsecond=0)
        selected = pub_date.replace(second=0, microsecond=0)
        if selected < current:
            if self.instance.pk and self.instance.pub_date:
                original = self.instance.pub_date.replace(
                    second=0, microsecond=0
                )
                if selected == original:
                    return pub_date
            raise forms.ValidationError(
                'Дата публикации не может быть раньше текущего времени.'
            )
        return pub_date


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)


class RegistrationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            'username', 'first_name', 'last_name', 'email',
        )


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = (
            'first_name', 'last_name', 'username', 'email',
        )
