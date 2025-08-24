from django import forms
from .models import ProjectIdea

class ProjectIdeaForm(forms.ModelForm):
    class Meta:
        model = ProjectIdea
        fields = ['title', 'category', 'basic_description', 'detailed_description', 'attachments', 'project_links', 'future_scope']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter a descriptive title for your idea'}),
            'category': forms.Select(),  
            'basic_description': forms.TextInput(attrs={'placeholder': 'Briefly describe your idea in 50 words'}),
            'detailed_description': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Provide a detailed description of your ideassss'}),
            'attachments': forms.ClearableFileInput(attrs={'accept': 'image/*,video/*,application/pdf'}),
            'project_links': forms.URLInput(attrs={'placeholder': 'Provide any related project links'}),
            'future_scope': forms.Textarea(attrs={
                'rows': 3, 
                'placeholder': 'Outline the future scope as bullet points (e.g., \u2022 Point 1\n\u2022 Point 2\n\u2022 Point 3)'
            }),
        }

    def __init__(self, *args, **kwargs):
        super(ProjectIdeaForm, self).__init__(*args, **kwargs)
        self.fields['title'].required = True
        self.fields['category'].required = True
        self.fields['basic_description'].required = True

    def clean_attachments(self):
        attachment = self.cleaned_data.get('attachments')
        if attachment:
            if attachment.size > 104857600:  # 100 MB
                raise forms.ValidationError("Attachment file size should not exceed 100 MB.")
        return attachment
