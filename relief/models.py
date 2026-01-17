from django.db import models

# Create your models here.


class Login(models.Model):
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=100)
    usertype=models.CharField(max_length=100)
    logstatus=models.IntegerField(default=0)

class User(models.Model):
    name=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    contact=models.IntegerField()
    loginid=models.ForeignKey(Login,on_delete=models.CASCADE)

class Camp(models.Model):
    name=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    panchayat=models.CharField(max_length=100)
    taluk=models.CharField(max_length=100)
    contact=models.IntegerField()
    loginid=models.ForeignKey(Login,on_delete=models.CASCADE)

class Station(models.Model):
    stationid = models.IntegerField()
    name=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    contact=models.IntegerField()
    loginid=models.ForeignKey(Login,on_delete=models.CASCADE)

class Volunteer(models.Model):
    name=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    dob=models.DateField()
    district=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    contact=models.IntegerField()
    loginid=models.ForeignKey(Login,on_delete=models.CASCADE)
    isavailable=models.IntegerField(default=0)
    idcard=models.FileField(upload_to='media/',default=0)
    


class Refugee(models.Model):
    name=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    picture=models.FileField(upload_to='media/',default=0)
    address=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    panchayat=models.CharField(max_length=100)
    contact=models.IntegerField()
    currentdate=models.DateField(auto_now_add=True)
    campid=models.ForeignKey(Camp,on_delete=models.CASCADE)

class Needs(models.Model):
    needs=models.TextField()
    reply=models.TextField(null=True)
    currentdate=models.DateField(auto_now_add=True)
    campid=models.ForeignKey(Camp,on_delete=models.CASCADE)

class VolunteerNeeds(models.Model):
    volneeds=models.IntegerField()
    currentdate=models.DateField(auto_now_add=True)
    campid=models.ForeignKey(Camp,on_delete=models.CASCADE)

    
class AssignedVolunteers(models.Model):
    assignstatus=models.IntegerField(default=0)
    volneeds_id=models.ForeignKey(VolunteerNeeds,on_delete=models.CASCADE)
    volunteer_id=models.ForeignKey(Volunteer,on_delete=models.CASCADE)
    currentdate=models.DateField(auto_now_add=True)


class VolunteerDuty(models.Model):
    duty=models.TextField()
    volunteer_id=models.ForeignKey(Volunteer,on_delete=models.CASCADE)
    campid=models.ForeignKey(Camp,on_delete=models.CASCADE)
    completestatus=models.IntegerField(default=0)
    currentdate=models.DateField(auto_now_add=True)


class FundRequest(models.Model):
    userid=models.ForeignKey(User,on_delete=models.CASCADE)
    description=models.TextField()
    file=models.FileField(upload_to='media/')
    address=models.CharField(max_length=100)
    village=models.CharField(max_length=100)
    panchayat=models.CharField(max_length=100)
    wardnumber=models.IntegerField(default=0)
    housenumber=models.CharField(max_length=100)
    status=models.IntegerField(default=0)
    paymentstatus=models.IntegerField(default=0)
    currentdate=models.DateField(auto_now_add=True)


class Payment(models.Model):
    cardholder=models.CharField(max_length=100)
    cardnumber=models.IntegerField()
    cvv=models.IntegerField()
    expirydate=models.CharField(max_length=100)
    requestid=models.ForeignKey(FundRequest,on_delete=models.CASCADE)
    currentdate=models.DateField(auto_now_add=True)
    amount=models.IntegerField(default=400000)


class Complaint(models.Model):
    loginid=models.ForeignKey(Login,on_delete=models.CASCADE)
    complaint=models.TextField()
    reply=models.TextField(null=0,blank=0)
    currentdate=models.DateField(auto_now_add=True)


class MissingPerson(models.Model):
    name=models.CharField(max_length=100)
    photo=models.FileField(upload_to='media/')
    age=models.IntegerField()
    gender=models.CharField(max_length=100)
    contact=models.IntegerField()
    district=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    missingdate=models.DateField()
    missingplace=models.CharField(max_length=100)
    isfound = models.BooleanField(default=False)
    found_in_camp = models.CharField(max_length=100, null=True, blank=True) 
    userid=models.ForeignKey(User,on_delete=models.CASCADE)
    currentdate=models.DateField(auto_now_add=True)
    status=models.IntegerField(default=0)
    



class MissingVehicle(models.Model):
    vehiclenumber=models.CharField(max_length=100)
    pic=models.FileField(upload_to='media/')
    vehicledetails=models.TextField()
    userid=models.ForeignKey(User,on_delete=models.CASCADE)
    stationid=models.ForeignKey(Station,on_delete=models.CASCADE)
    status=models.IntegerField(default=0)
    currentdate=models.DateField(auto_now_add=True)

class Alert(models.Model):
    message = models.TextField()
    currentdate = models.DateField(auto_now_add=True)

      



