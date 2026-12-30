from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from .models import Patient, Treatment

class PatientForm(forms.ModelForm):
    username = forms.CharField(max_length=150, label="Nom d'utilisateur du patient")
    password = forms.CharField(widget=forms.PasswordInput, label="Mot de passe")
    email = forms.EmailField(required=False, label="Email (optionnel)")

    class Meta:
        model = Patient
        fields = ["first_name", "last_name", "age", "gender"]
        widgets = {
            "first_name": forms.TextInput(attrs={"placeholder": "Prénom"}),
            "last_name": forms.TextInput(attrs={"placeholder": "Nom"}),
            "age": forms.NumberInput(attrs={"placeholder": "Âge"}),
            "gender": forms.Select(choices=[
                ("", "Sélectionner le genre"),
                ("Femme", "Femme"),
                ("Homme", "Homme"),
            ]),
        }

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Ce nom d'utilisateur est déjà pris.")
        return username

    def clean_password(self):
        password = self.cleaned_data['password']
        validate_password(password)
        return password


class TreatmentForm(forms.ModelForm):
    class Meta:
        model = Treatment
        fields = ['notes', 'medications', 'followup_date']
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Recommandations médicales, conseils de mode de vie...'}),
            'medications': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Médicaments prescrits, dosages...'}),
            'followup_date': forms.DateInput(attrs={'type': 'date'}),
        }
        labels = {
            'notes': 'Recommandations',
            'medications': 'Médicaments (optionnel)',
            'followup_date': 'Date de suivi (optionnel)',
        }

class OsteoporosisPredictionForm(forms.Form):
    Age = forms.IntegerField(
        min_value=1,
        max_value=120,
        label="Age",
        widget=forms.NumberInput(attrs={"class": "form-control", "placeholder": "Ex: 65"})
    )

    Gender = forms.ChoiceField(
        choices=[("Male", "Male"), ("Female", "Female")],
        label="Gender",
        widget=forms.Select(attrs={"class": "form-control"})
    )

    Hormonal_Changes = forms.ChoiceField(
        choices=[("Normal", "Normal"), ("Postmenopausal", "Postmenopausal")],
        label="Hormonal Changes",
        widget=forms.Select(attrs={"class": "form-control"})
    )

    Family_History = forms.ChoiceField(
        choices=[("Yes", "Yes"), ("No", "No")],
        label="Family History",
        widget=forms.Select(attrs={"class": "form-control"})
    )

    Race_Ethnicity = forms.ChoiceField(
        choices=[
            ("Asian", "Asian"),
            ("Caucasian", "Caucasian"),
            ("African American", "African American"),
        ],
        label="Race/Ethnicity",
        widget=forms.Select(attrs={"class": "form-control"})
    )

    Body_Weight = forms.ChoiceField(
        choices=[("Normal", "Normal"), ("Underweight", "Underweight")],
        label="Body Weight",
        widget=forms.Select(attrs={"class": "form-control"})
    )

    Calcium_Intake = forms.ChoiceField(
        choices=[("Low", "Low"), ("Adequate", "Adequate")],
        label="Calcium Intake",
        widget=forms.Select(attrs={"class": "form-control"})
    )

    Vitamin_D_Intake = forms.ChoiceField(
        choices=[("Sufficient", "Sufficient"), ("Insufficient", "Insufficient")],
        label="Vitamin D Intake",
        widget=forms.Select(attrs={"class": "form-control"})
    )

    Physical_Activity = forms.ChoiceField(
        choices=[("Active", "Active"), ("Sedentary", "Sedentary")],
        label="Physical Activity",
        widget=forms.Select(attrs={"class": "form-control"})
    )

    Smoking = forms.ChoiceField(
        choices=[("Yes", "Yes"), ("No", "No")],
        label="Smoking",
        widget=forms.Select(attrs={"class": "form-control"})
    )

    Alcohol_Consumption = forms.ChoiceField(
        choices=[("None", "None"), ("Moderate", "Moderate")],
        label="Alcohol Consumption",
        widget=forms.Select(attrs={"class": "form-control"})
    )

    Medical_Conditions = forms.ChoiceField(
        choices=[
            ("None", "None"),
            ("Rheumatoid Arthritis", "Rheumatoid Arthritis"),
            ("Hyperthyroidism", "Hyperthyroidism"),
        ],
        label="Medical Conditions",
        widget=forms.Select(attrs={"class": "form-control"})
    )

    Medications = forms.ChoiceField(
        choices=[
            ("None", "None"),
            ("Corticosteroids", "Corticosteroids"),
        ],
        label="Medications",
        widget=forms.Select(attrs={"class": "form-control"})
    )

    Prior_Fractures = forms.ChoiceField(
        choices=[("Yes", "Yes"), ("No", "No")],
        label="Prior Fractures",
        widget=forms.Select(attrs={"class": "form-control"})
    )

    Model = forms.ChoiceField(
        choices=[
            ("cat", "CatBoost"),
            ("xgb", "XGBoost"),
            ("rf", "Random Forest"),
            ("lr", "Logistic Regression"),
        ],
        label="Model",
        initial="cat",
        widget=forms.Select(attrs={"class": "form-control"})
    )
