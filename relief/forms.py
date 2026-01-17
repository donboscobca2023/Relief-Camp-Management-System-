from django import forms
from .models import *

GENDER_CHOICES = [
    ('', 'Select Gender'),
    ('male', 'Male'),
    ('female', 'Female'),
    ('other', 'Other'),
]
class LoginForm(forms.ModelForm):
    password=forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model=Login
        fields=['email','password']

class LoginEditForm(forms.ModelForm):

    class Meta:
        model=Login
        fields=['email']


class CampForm(forms.ModelForm):
    class Meta:
        model=Camp
        fields=['name','district','panchayat','taluk','contact']

class StationForm(forms.ModelForm):
    class Meta:
        model=Station
        fields=['stationid','name','address','state','district','city','contact']

class VolunteerForm(forms.ModelForm):
    dob=forms.DateField(label="Date Of Birth",widget=forms.DateInput(attrs={'class':'form-control','type':'date'}))
    gender = forms.ChoiceField(
        choices=GENDER_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    idcard = forms.FileField(
        label="Upload Necessary ID",
        widget=forms.ClearableFileInput(attrs={'class': 'form-control'})
    )
    class Meta:
        model = Volunteer
        fields = ['name', 'gender', 'dob', 'district', 'city', 'contact', 'idcard']

class UserForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['name','address','district','city','contact']

class CustomLoginForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    
class RefugeeForm(forms.ModelForm):
    gender = forms.ChoiceField(
        choices=GENDER_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )

   
    class Meta:
        model=Refugee
        fields=['name','gender','picture','address','district','city','panchayat','contact']


class NeedsForm(forms.ModelForm):
    class Meta:
        model=Needs
        fields=['needs']

class NeedsReplyForm(forms.ModelForm):
    class Meta:
        model=Needs
        fields=['reply']
        widgets={
            
            'reply':forms.TextInput(attrs={'class':'form-control'}),
        }

class AddVolunteerForm(forms.ModelForm):
    volneeds=forms.IntegerField(label="Volunteer Need",widget=forms.NumberInput(attrs={'class':'form-control'}))
    class Meta:
        model=VolunteerNeeds
        fields=['volneeds']

class DutyForm(forms.ModelForm):
    duty=forms.CharField(label="Duty of Volunteer",widget=forms.TextInput(attrs={'class':'form-control'}))
    class Meta:
        model=VolunteerDuty
        fields=['duty']


class FundRequestForm(forms.ModelForm):
    file=forms.FileField(label="Upload Necessary Documents",widget=forms.ClearableFileInput(attrs={'class':'form-control'}))
    housenumber=forms.CharField(label="House Number",widget=forms.TextInput(attrs={'class':'form-control'}))
    wardnumber=forms.CharField(label="Ward Number",widget=forms.NumberInput(attrs={'class':'form-control'}))
    class Meta:
        model=FundRequest
        fields=['description','file','address','village','panchayat','wardnumber','housenumber']


class PaymentForm(forms.ModelForm):
    cardholder=forms.CharField(label="Name Of Card Holder",widget=forms.TextInput(attrs={'class':'form-control'}))
    expirydate=forms.CharField(label="Expiry Date",widget=forms.TextInput(attrs={'placeholder':'MM/YY'}))
    amount=forms.IntegerField(label="Amount",widget=forms.NumberInput(attrs={'class':'form-control'}))
    class Meta:
        model=Payment
        fields=['cardholder','cardnumber','cvv','expirydate','amount']


class ComplaintForm(forms.ModelForm):
    complaint=forms.CharField(label="Complaint Details",widget=forms.Textarea(attrs={'class':'form-control'}))
    class Meta:
        model=Complaint
        fields=['complaint']


class ComplaintReplyForm(forms.ModelForm):
    class Meta:
        model=Complaint
        fields=['reply']
        widgets={
            
            'reply':forms.TextInput(attrs={'class':'form-control'}),
        }


class MissingPersonForm(forms.ModelForm):
    missingdate=forms.DateField(label="Person Missing Date",widget=forms.DateInput(attrs={'class':'form-control','type':'date'}))
    missingplace=forms.CharField(label="Person Missing Place",widget=forms.TextInput(attrs={'class':'form-control'}))
    photo=forms.FileField(label="Upload Missing Person Photo",widget=forms.ClearableFileInput(attrs={'class':'form-control'}))
    gender = forms.ChoiceField(
        choices=GENDER_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model=MissingPerson
        fields=['name','photo','age','gender','contact','district','city','address','missingdate','missingplace']


class MissingVehicleForm(forms.ModelForm):
    vehiclenumber=forms.CharField(label="Missing Vehicle Number",widget=forms.TextInput(attrs={'class':'form-control'}))
    pic=forms.FileField(label="Upload Missing Vehicle Photo",widget=forms.ClearableFileInput(attrs={'class':'form-control'}))
    vehicledetails=forms.CharField(label="Vehicle Details",widget=forms.Textarea(attrs={'class':'form-control'}))
    
    class Meta:
        model=MissingVehicle
        fields=['vehiclenumber','pic','vehicledetails']

class AlertForm(forms.ModelForm):
    class Meta:
        model = Alert
        fields = ['message']