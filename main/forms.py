from django import forms


class TaskAdd(forms.Form):
    task_name = forms.CharField(max_length=50, label='Task name')
    task_description = forms.TextInput(max_length=150, label='Unput task description')
    end_date = forms.DateTimeField()