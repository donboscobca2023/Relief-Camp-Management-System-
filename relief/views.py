from django.shortcuts import render, redirect,get_object_or_404
from .forms import *
from .models import *
from django.contrib import messages
from django.db.models import Q



def landing(request):
    alerts = Alert.objects.all().order_by('-currentdate')
    return render(request, 'landing.html', {'alerts': alerts})

def admin_dash(request):
    user=User.objects.all().count
    camp=Camp.objects.all().count
    volunteer=Volunteer.objects.all().count
    station=Station.objects.all().count
    context={
        'user':user,
        'camp':camp,
        'volunteer':volunteer,
        'station':station
    }


    return render(request, 'admin_dash.html',context)

def alert_view(request):
    alerts = Alert.objects.all().order_by('-currentdate')
    return render(request, 'alert_view.html', {'alerts': alerts})



def camp_user(request):
    if request.method=='POST':
        form= CampForm(request.POST)
        form1=LoginForm(request.POST)
        if form.is_valid() and form1.is_valid():
            a=form1.save(commit=False)
            a.usertype="camp"
            a.save()
            b=form.save(commit=False)
            b.loginid=a
            b.save()
            messages.success(request,'Registration Successfull')
            return redirect('landing')
    else:
        form=CampForm()
        form1=LoginForm()
    return render(request,'register.html',{'form':form,'form1':form1})

def station_user(request):
    if request.method=='POST':
        form= StationForm(request.POST)
        form1=LoginForm(request.POST)
        if form.is_valid() and form1.is_valid():
            a=form1.save(commit=False)
            a.usertype="station"
            a.save()
            b=form.save(commit=False)
            b.loginid=a
            b.save()
            messages.success(request,'Registration Successfull')
            return redirect('landing')
    else:
        form=StationForm()
        form1=LoginForm()
    return render(request,'stationreg.html',{'form':form,'form1':form1})


def volunteer_reg(request):
    if request.method=='POST':
        form= VolunteerForm(request.POST, request.FILES)
        form1=LoginForm(request.POST)
        if form.is_valid() and form1.is_valid():
            a=form1.save(commit=False)
            a.usertype="volunteer"
            a.save()
            b=form.save(commit=False)
            b.loginid=a
            b.save()
            messages.success(request,'Registration Successfull')
            return redirect('landing')
    else:
        form=VolunteerForm()
        form1=LoginForm()
    return render(request,'volreg.html',{'form':form,'form1':form1})

def user_rel(request):
    if request.method=='POST':
        form= UserForm(request.POST)
        form1=LoginForm(request.POST)
        if form.is_valid() and form1.is_valid():
            a=form1.save(commit=False)
            a.usertype="public"
            a.save()
            b=form.save(commit=False)
            b.loginid=a
            b.save()
            messages.success(request,'Registration Successfull')
            return redirect('landing')
    else:
        form=UserForm()
        form1=LoginForm()
    return render(request,'userreg.html',{'form':form,'form1':form1})

def vol_list(request):
    vols=Volunteer.objects.all()
    return render(request, 'vollist.html',{'vols':vols})

def vol_approve(request,id):
    log = get_object_or_404(Login,id=id)
    log.logstatus=1
    log.save()
    return redirect('vollist')

def vol_reject(request,id):
    log = get_object_or_404(Login,id=id)
    log.logstatus=2
    log.save()
    return redirect('vollist')

def user_list(request):
    users=User.objects.all()
    return render(request, 'userlist.html',{'users':users})



def station_list(request):
    stations=Station.objects.all()
    return render(request, 'stationlist.html',{'stations':stations})

def station_approve(request,id):
    log = get_object_or_404(Login,id=id)
    log.logstatus=1
    log.save()
    return redirect('stationlist')

def station_reject(request,id):
    log = get_object_or_404(Login,id=id)
    log.logstatus=2
    log.save()
    return redirect('stationlist')

def camp_list(request):
    camps=Camp.objects.all()
    return render(request, 'camplist.html',{'camps':camps})


def camp_approve(request,id):
    log = get_object_or_404(Login,id=id)
    log.logstatus=1
    log.save()
    return redirect('camplist')

def camp_reject(request,id):
    log = get_object_or_404(Login,id=id)
    log.logstatus=2
    log.save()
    return redirect('camplist')


def login(request):
    if request.method=='POST':
       
        form=CustomLoginForm(request.POST)
        if form.is_valid():
            email=form.cleaned_data['email']
            password=form.cleaned_data['password']
            if email=="admin@gmail.com" and password =="admin123":
                return redirect('admin_dash')
        

        try:
            data=Login.objects.get(email=email,password=password)
            if data.usertype=="public":
                request.session['user_id']=data.id
                return redirect('userhome')
            elif data.usertype=="camp"and data.logstatus==1:
                request.session['camp_id']=data.id
                return redirect('camphome')
            elif data.usertype=="station"and data.logstatus==1:
                request.session['station_id']=data.id
                return redirect('stationhome')
            elif data.usertype=="volunteer" and data.logstatus==1:
                request.session['volunteer_id']=data.id
                return redirect('volunteerhome')
            else:
                return render (request,'login.html',{"msg":"Waiting for Approval",'form':form})
        except Login.DoesNotExist:

            return render (request, 'login.html',{"msg":"invalid email or password",'form':form})
    else:
        form=CustomLoginForm()
    return render(request,'login.html',{'form':form})



def logout(request):
    request.session.flush()
    return redirect('landing') 

def pub_home(request):
    id=request.session.get('user_id')
    if not id:
        return redirect('login')
    
    alerts = Alert.objects.all().order_by('-currentdate')
    return render(request, 'userhome.html', {'alerts': alerts})


def camp_home(request):
    id=request.session.get('camp_id')
    if not id:
        return redirect('login')
    alerts = Alert.objects.all().order_by('-currentdate')
    return render(request, 'camphome.html', {'alerts': alerts})

def st_home(request):
    id=request.session.get('station_id')
    if not id:
        return redirect('login')
    alerts = Alert.objects.all().order_by('-currentdate')
    return render(request, 'stationhome.html', {'alerts': alerts})

def vol_home(request):
    id=request.session.get('volunteer_id')
    if not id:
        return redirect('login')
    alerts = Alert.objects.all().order_by('-currentdate')
    return render(request,'volunteerhome.html', {'alerts': alerts})

def refugee_reg(request):
    id=request.session.get('camp_id')
    if not id:
        return redirect('login')
    cpid=Camp.objects.get(loginid=id)
    if request.method=='POST':
        form= RefugeeForm(request.POST,request.FILES)
        if form.is_valid():
            b=form.save(commit=False)
            b.campid=cpid
            b.save()
            messages.success(request,'Registration Successfull')
            return redirect('camphome')
    else:
        form=RefugeeForm()
     
    return render(request,'refugeereg.html',{'form':form})

def ref_list(request):
    refugees=Refugee.objects.all()
    return render(request, 'refugeelist.html',{'refugees':refugees})

def edit_ref(request,id):
    refugee=get_object_or_404(Refugee,id=id)
    id=request.session.get('camp_id')
    if not id:
        return redirect('login')
    if request.method=='POST':
        form=RefugeeForm(request.POST , request.FILES ,instance=refugee)
        if form.is_valid():
            form.save()
            messages.success(request,'Edit Request submitted')
            return redirect('refugeelist')
    else:
        form=RefugeeForm(instance=refugee)
    return render(request,'editref.html',{'form':form})

def delete_ref(request,id):
    refugee=get_object_or_404(Refugee,id=id)
    refugee.delete()
    return redirect('refugeelist')




def search_ref(request):

    query = request.GET.get('q')

    refugees = Refugee.objects.all()

    if query:

        refugees = refugees.filter(

            Q(name__icontains=query) |

            Q(district__icontains=query) |

            Q(contact__icontains=query)  

        )

    return render(request, 'refsearch.html', {'refugees': refugees, 'query': query})
    

def camp_needs(request):
    id=request.session.get('camp_id')
    if not id:
        return redirect('login')
    cpid=Camp.objects.get(loginid=id)
    
    if request.method=='POST':
        form= NeedsForm(request.POST)
        if form.is_valid():
            b=form.save(commit=False)
            b.campid=cpid
            b.save()
            messages.success(request,'Needs Added Successfull')
            return redirect('camphome')
    else:
        form=NeedsForm()
     
    return render(request,'needs.html',{'form':form})

def need_list(request):
    camp_login_id = request.session.get('camp_id') 
    if not camp_login_id:
        return redirect('login') 
    needs = Needs.objects.filter(campid__loginid=camp_login_id)
    return render(request, 'needslist.html',{'needs':needs})


def edit_need(request,id):
    needs=get_object_or_404(Needs,id=id)
    camp_login_id = request.session.get('camp_id') 
    if not camp_login_id:
        return redirect('login') 
    if request.method=='POST':
        form=NeedsForm(request.POST,instance=needs)
        if form.is_valid():
            form.save()
            messages.success(request,'Edit Request submitted')
            return redirect('needlist')
    else:
        form=NeedsForm(instance=needs)
    return render(request,'editneed.html',{'form':form})

def delete_need(request,id):
    needs=get_object_or_404(Needs,id=id)
    needs.delete()
    return redirect('needlist')


def edit_user(request):
    id=request.session.get('user_id')
    if not id:
        return redirect('login')
    user=User.objects.get(loginid=id)
    log=Login.objects.get(id=id)

    if request.method=='POST':
        form= UserForm(request.POST,instance=user)
        form1=LoginEditForm(request.POST,instance=log)
        if form.is_valid() and form1.is_valid():
            form.save()
            form1.save()
            messages.success(request,'Updation Successful')
            return redirect('userhome')
    else:
        form=UserForm(instance=user)
        form1=LoginEditForm(instance=log)
     
    return render(request,'edituser.html',{'form':form,'form1':form1})

def edit_camp(request):
    id=request.session.get('camp_id')
    if not id:
        return redirect('login')
    camp=Camp.objects.get(loginid=id)
    log=Login.objects.get(id=id)
    if request.method=='POST':
        form= CampForm(request.POST,instance=camp)
        form1=LoginEditForm(request.POST,instance=log)
        if form.is_valid() and form1.is_valid():
            form.save()
            form1.save()
            messages.success(request,'Updation Successful')
            return redirect('camphome')
    else:
        form=CampForm(instance=camp)
        form1=LoginEditForm(instance=log)
     
    return render(request,'editcamp.html',{'form':form,'form1':form1})


def edit_station(request):
    id=request.session.get('station_id')
    if not id:
        return redirect('login')
    station=Station.objects.get(loginid=id)
    log=Login.objects.get(id=id)
    if request.method=='POST':
        form= StationForm(request.POST,instance=station)
        form1=LoginEditForm(request.POST,instance=log)
        if form.is_valid() and form1.is_valid():
            form.save()
            form1.save()
            messages.success(request,'Updation Successful')
            return redirect('stationhome')
    else:
        form=StationForm(instance=station)
        form1=LoginEditForm(instance=log)
     
    return render(request,'editstation.html',{'form':form,'form1':form1})


def edit_vol(request):
    id=request.session.get('volunteer_id')
    if not id:
        return redirect('login')
    volunteer=Volunteer.objects.get(loginid=id)
    log=Login.objects.get(id=id)
    if request.method=='POST':
        form= VolunteerForm(request.POST,request.FILES,instance=volunteer)
        form1=LoginEditForm(request.POST,instance=log)
        if form.is_valid() and form1.is_valid():
            form.save()
            form1.save()
            messages.success(request,'Updation Successful')
            return redirect('volunteerhome')
    else:
        form=VolunteerForm(instance=volunteer)
        form1=LoginEditForm(instance=log)
     
    return render(request,'editvol.html',{'form':form,'form1':form1})


def ad_needs(request):
    needs=Needs.objects.all()
    return render(request, 'adminneeds.html',{'needs':needs})

def reply_of(request,id):
    reply=get_object_or_404(Needs,id=id)
    if request.method=='POST':
        form=NeedsReplyForm(request.POST,instance=reply)
        if form.is_valid():
            form.save()
            messages.success(request,'Reply Successful')
            return redirect('adneeds')
    else:
        
        form=NeedsReplyForm(instance=reply)
    return render(request,'reply.html',{'form':form})

def adminof(request):
    return render(request,'adminheader.html')

def vol_need(request):
    id=request.session.get('camp_id')
    if not id:
        return redirect('login')
    cpid=Camp.objects.get(loginid=id)
    if request.method=='POST':
        form= AddVolunteerForm(request.POST)
        if form.is_valid():
            b=form.save(commit=False)
            b.campid=cpid
            b.save()
            messages.success(request,'Volunteer Request Successfull')
            return redirect('camphome')
    else:
        form=AddVolunteerForm()
     
    return render(request,'volneed.html',{'form':form})
#before
def ad_volneeds(request):
    volneeds=VolunteerNeeds.objects.all().order_by('-currentdate')
    return render(request, 'adminvolneed.html',{'volneeds':volneeds})
#after
def adminvol_list(request,id):
    volid=VolunteerNeeds.objects.get(id=id)
    vols=Volunteer.objects.all()
    return render(request, 'adminvollist.html',{'vols':vols,'volid':volid})

def assigned_volunteer(request,needid,volid):
    volneeds_id=VolunteerNeeds.objects.get(id=needid)
    volunteer_id=Volunteer.objects.get(id=volid)
    AssignedVolunteers.objects.create(volneeds_id=volneeds_id,volunteer_id=volunteer_id)
    volunteer_id.isavailable=1
    volunteer_id.save()
    return redirect('advollist', id=needid)


def campvol_list(request):
    volid=request.session.get('camp_id')
    if not volid:
        return redirect('login')
    cpid=Camp.objects.get(loginid=volid)
    vols=AssignedVolunteers.objects.filter(volneeds_id__campid=cpid)
    return render(request, 'camp_vollist.html',{'vols':vols})


def volunteer_assigned(request):
    volid=request.session.get('volunteer_id')
    if not volid:
        return redirect('login')
    vid=Volunteer.objects.get(loginid=volid)
    vols=AssignedVolunteers.objects.filter(volunteer_id=vid)
    return render(request, 'vol_assign_list.html',{'vols':vols})


def assign_duty(request,id,volaid):
    camp_login_id = request.session.get('camp_id')
    camp = Camp.objects.get(loginid=camp_login_id)
    volid = get_object_or_404(Volunteer,id=id)
    assignedid=get_object_or_404(AssignedVolunteers,id=volaid)
    if request.method == 'POST':
        form = DutyForm(request.POST)
        if form.is_valid():
            duty = form.save(commit=False)
            duty.campid = camp
            duty.volunteer_id = volid
            duty.save()
            assignedid.assignstatus=1
            assignedid.save()
            
            messages.success(request, "Duty assigned successfully.")
            return redirect('campassignedvol')
    else:
        form = DutyForm()
        

    return render(request, 'campvolduty.html', {'form': form})


def campduty_list(request):
    campid=request.session.get('camp_id')
    if not campid:
        return redirect('login')
    cpid=Camp.objects.get(loginid=campid)
    vols=VolunteerDuty.objects.filter(campid=cpid).order_by('-currentdate')
    return render(request, 'camp_duty_assignedlist.html',{'vols':vols})


def volunteer_dutyassigned(request):
    volid=request.session.get('volunteer_id')
    if not volid:
        return redirect('login')
    vid=Volunteer.objects.get(loginid=volid)
    vols=AssignedVolunteers.objects.filter(volunteer_id=vid)
    duties = VolunteerDuty.objects.filter(volunteer_id=vid).order_by('-currentdate')
    return render(request, 'duty_volunteer.html',{'vols':vols,'duties': duties})

# def mark_duty_complete(request, dutyid):
#     duty = get_object_or_404(VolunteerDuty, id=dutyid)
    # assign = get_object_or_404(AssignedVolunteers,volunteer_id = duty.volunteer_id)
    # volid = request.session.get('volunteer_id')
    # duty.completestatus = 1
    # duty.volunteer_id.isavailable = 0
  
    # duty.save()
    # messages.success(request, "Duty marked as completed.")
    # return redirect('dutyvol') 
    # if volid:
    #     return redirect('dutyvol') 
    # else:
    #     return redirect('dutycamp')
    
def mark_duty_complete(request, dutyid):
    duty = get_object_or_404(VolunteerDuty, id=dutyid)
    duty.completestatus = 1
    duty.volunteer_id.isavailable = 0
    duty.save()
    duty.volunteer_id.save() 
    messages.success(request, "Duty marked as completed.")
    return redirect('dutyvol')

def create_fund_request(request):
    id=request.session.get('user_id')
    if not id:
        return redirect('login')
    userid=User.objects.get(loginid=id)
    if request.method == 'POST':
        form = FundRequestForm(request.POST, request.FILES)
        if form.is_valid():
            fundrequest = form.save(commit=False)
            fundrequest.userid = userid
            fundrequest.save()
            messages.success(request, "Fund Request Submitted.")
            return redirect('userhome')
            
    else:
        form = FundRequestForm()

    return render(request, 'fundrequest.html', {'form': form})


def ad_fundrequests(request):
    fund=FundRequest.objects.all().order_by('-currentdate')
    return render(request, 'adminfundrequest.html',{'fund':fund})

def approve_fund(request,id):
    fund_request = get_object_or_404(FundRequest, id=id)
    fund_request.status=1
    fund_request.save()
    return redirect('adfund')




def user_fund_requests(request):
    userid = request.session.get('user_id')
    if not userid:
        return redirect('login')
    fund = FundRequest.objects.filter(userid__loginid=userid).order_by('-currentdate')
    return render(request, 'fundrequestdisplay.html', {'fund': fund})

def edit_fundrequest(request,id):
    fund=get_object_or_404(FundRequest,id=id)
    userid = request.session.get('user_id')
    if not userid:
        return redirect('login')
    if request.method=='POST':
        form=FundRequestForm(request.POST,request.FILES,instance=fund)
        if form.is_valid():
            form.save()
            messages.success(request,'Edit Request submitted')
            return redirect('userfund')
    else:
        form=FundRequestForm(instance=fund)
    return render(request,'editfundrequest.html',{'form':form})

def delete_fundrequest(request,id):
    fund=get_object_or_404(FundRequest,id=id)
    fund.delete()
    return redirect('userfund')


def make_payment(request,id):
    fund = get_object_or_404(FundRequest, id=id)
    if request.method == 'POST':
        
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.requestid = fund
            payment.save()
            fund.paymentstatus=1
            fund.save()
            messages.success(request,'Payment successful.')
            return redirect('adfund')
    else:
        form = PaymentForm()
    return render(request,'payment.html',{'form': form,'fund': fund})


def camp_complaint(request):
    id=request.session.get('camp_id')
    if not id:
        return redirect('login')
    cpid=Login.objects.get(id=id)
    if request.method=='POST':
        form= ComplaintForm(request.POST)
        if form.is_valid():
            b=form.save(commit=False)
            b.loginid=cpid
            b.save()
            messages.success(request,'Complaint Registered Successfully')
            return redirect('camphome')
    else:
        form=ComplaintForm()
     
    return render(request,'camp_complaint.html',{'form':form})


def campcomplaint_view(request):
    camp_login_id = request.session.get('camp_id') 
    if not camp_login_id:
        return redirect('login')
    complaint = Complaint.objects.filter(loginid=camp_login_id)
    return render(request, 'campcomplaint_view.html',{'complaint':complaint})


def editcamp_complaint(request,id):
    complaints=get_object_or_404(Complaint,id=id)
    camp_login_id = request.session.get('camp_id') 
    if not camp_login_id:
        return redirect('login')
    if request.method=='POST':
        form=ComplaintForm(request.POST,instance=complaints)
        if form.is_valid():
            form.save()
            messages.success(request,'Edit Request submitted')
            return redirect('campcomplaint_view')
    else:
        form=ComplaintForm(instance=complaints)
    return render(request,'editcamp_complaint.html',{'form':form})

def deletecamp_complaint(request,id):
    complaints=get_object_or_404(Complaint,id=id)
    complaints.delete()
    return redirect('campcomplaint_view')


def user_complaint(request):
    id=request.session.get('user_id')
    if not id:
        return redirect('login')
    uid=Login.objects.get(id=id)
    if request.method=='POST':
        form= ComplaintForm(request.POST)
        if form.is_valid():
            b=form.save(commit=False)
            b.loginid=uid
            b.save()
            messages.success(request,'Complaint Registered Successfully')
            return redirect('userhome')
    else:
        form=ComplaintForm()
     
    return render(request,'user_complaint.html',{'form':form})


def usercomplaint_view(request):
    user_login_id = request.session.get('user_id') 
    if not user_login_id:
        return redirect('login')
    complaint = Complaint.objects.filter(loginid=user_login_id)
    return render(request, 'usercomplaint_view.html',{'complaint':complaint})


def edituser_complaint(request,id):
    complaints=get_object_or_404(Complaint,id=id)
    user_login_id = request.session.get('user_id') 
    if not user_login_id:
        return redirect('login')
    if request.method=='POST':
        form=ComplaintForm(request.POST,instance=complaints)
        if form.is_valid():
            form.save()
            messages.success(request,'Edit Request submitted')
            return redirect('usercomplaint_view')
    else:
        form=ComplaintForm(instance=complaints)
    return render(request,'edituser_complaint.html',{'form':form})

def deleteuser_complaint(request,id):
    complaints=get_object_or_404(Complaint,id=id)
    complaints.delete()
    return redirect('usercomplaint_view')


def volunteer_complaint(request):
    id=request.session.get('volunteer_id')
    if not id:
        return redirect('login')
    uid=Login.objects.get(id=id)
    if request.method=='POST':
        form= ComplaintForm(request.POST)
        if form.is_valid():
            b=form.save(commit=False)
            b.loginid=uid
            b.save()
            messages.success(request,'Complaint Registered Successfully')
            return redirect('volunteerhome')
    else:
        form=ComplaintForm()
     
    return render(request,'volunteer_complaint.html',{'form':form})




def volunteercomplaint_view(request):
    vol_login_id = request.session.get('volunteer_id') 
    if not vol_login_id:
        return redirect('login')
    complaint = Complaint.objects.filter(loginid=vol_login_id)
    return render(request, 'volunteercomplaint_view.html',{'complaint':complaint})


def editvol_complaint(request,id):
    complaints=get_object_or_404(Complaint,id=id)
    vol_login_id = request.session.get('volunteer_id') 
    if not vol_login_id:
        return redirect('login')
    if request.method=='POST':
        form=ComplaintForm(request.POST,instance=complaints)
        if form.is_valid():
            form.save()
            messages.success(request,'Edit Request submitted')
            return redirect('volcomplaint_view')
    else:
        form=ComplaintForm(instance=complaints)
    return render(request,'editvol_complaint.html',{'form':form})

def deletevol_complaint(request,id):
    complaints=get_object_or_404(Complaint,id=id)
    complaints.delete()
    return redirect('volcomplaint_view')






def ad_complaints_view(request):
    complaint=Complaint.objects.all()
    return render(request, 'admincomplaint_view.html',{'complaint':complaint})

def complaint_reply(request,id):
    reply=get_object_or_404(Complaint,id=id)
    if request.method=='POST':
        form=ComplaintReplyForm(request.POST,instance=reply)
        if form.is_valid():
            form.save()
            
            return redirect('ad_complaints_view')
    else:
        
        form=ComplaintReplyForm(instance=reply)
    return render(request,'complaint_reply.html',{'form':form})



def missing_person(request):
    id=request.session.get('user_id')
    if not id:
        return redirect('login')
    uid=User.objects.get(loginid=id)
    if request.method=='POST':
        form= MissingPersonForm(request.POST, request.FILES)
        if form.is_valid():
            b=form.save(commit=False)
            b.userid=uid
            b.save()
            messages.success(request,'Missing Person Details Added Successfully')
            return redirect('userhome')
    else:
        form=MissingPersonForm()
     
    return render(request,'missingperson.html',{'form':form})



def missingperson_view(request):
    user_login_id = request.session.get('user_id') 
    if not user_login_id:
        return redirect('login')
    missing = MissingPerson.objects.filter(userid__loginid=user_login_id)
    return render(request, 'missingperson_view.html',{'missing':missing})


def edit_missing(request,id):
    missing=get_object_or_404(MissingPerson,id=id)
    user_login_id = request.session.get('user_id') 
    if not user_login_id:
        return redirect('login')
    if request.method=='POST':
        form=MissingPersonForm(request.POST,instance=missing)
        if form.is_valid():
            form.save()
            messages.success(request,'Edit Request submitted')
            return redirect('missingperson_view')
    else:
        form=MissingPersonForm(instance=missing)
    return render(request,'edit_missing.html',{'form':form})

def delete_missing(request,id):
    missings=get_object_or_404(MissingPerson,id=id)
    missings.delete()
    return redirect('missingperson_view')


def camp_missingperson_list(request):

    missing = MissingPerson.objects.all().order_by('-currentdate')
    return render(request, 'camp_missingperson_list.html', {'missing': missing})




def matching_missing_persons(request, mid):
    camp_id = request.session.get('camp_id')
    if not camp_id:
        return redirect('login')
    camp = Camp.objects.get(loginid=camp_id)

    missing = MissingPerson.objects.get(id=mid)

    matches = Refugee.objects.filter(
    campid=camp,
    name__iexact=missing.name,
    district__iexact=missing.district,
    city__iexact=missing.city,
    contact=missing.contact
)

    return render(request, 'camp_matched_missingpersons.html', {
        'missing': missing,
        'matches': matches,
    })


def confirm_missing_match(request, id):
    camp_id = request.session.get('camp_id')
    if not camp_id:
        return redirect('login')
    camp = Camp.objects.get(loginid=camp_id)

    missing = get_object_or_404(MissingPerson, id=id)
    missing.isfound = True
    missing.found_in_camp = camp.name 
    missing.save()

    messages.success(request, f"{missing.name} marked as found in {camp.name}")
    return redirect('matchedmissingperson_camp',missing.id)

def confirm_missing_nomatch(request, id):
    camp_id = request.session.get('camp_id')
    if not camp_id:
        return redirect('login')
    camp = Camp.objects.get(loginid=camp_id)

    missing = get_object_or_404(MissingPerson, id=id)
    missing.found_in_camp = "NotFound" 
    missing.save()

    messages.success(request, f"{missing.name} marked as not found in {camp.name}")
    return redirect('matchedmissingperson_camp',missing.id)


def station_missingperson_list(request):
    station_id = request.session.get('station_id')
    if not station_id:
        return redirect('login')
    station= Station.objects.get(loginid=station_id)
    missing = MissingPerson.objects.filter(isfound=False, found_in_camp = "NotFound").order_by('-currentdate')
    return render(request, 'station_missingperson.html', {'missing': missing})


def found_person(request,id):
    person = get_object_or_404(MissingPerson, id=id)
    person.status=1
    person.save()
    return redirect('station_missingperson_list')

def notfound_person(request,id):
    person = get_object_or_404(MissingPerson, id=id)
    person.status=2
    person.save()
    return redirect('station_missingperson_list')




def edit_missingvehicle(request,id):
    missing=get_object_or_404(MissingVehicle,id=id)
    user_login_id = request.session.get('user_id') 
    if not user_login_id:
        return redirect('login')
    if request.method=='POST':
        form=MissingVehicleForm(request.POST,instance=missing)
        if form.is_valid():
            form.save()
            messages.success(request,'Edit Request submitted')
            return redirect('missingvehicle_view')
    else:
        form=MissingVehicleForm(instance=missing)
    return render(request,'edit_missingvehicle.html',{'form':form})


def delete_missingvehicle(request,id):
    missings=get_object_or_404(MissingVehicle,id=id)
    missings.delete()
    return redirect('missingvehicle_view')


def search_station(request):
    query = request.GET.get('q')
    stations = Station.objects.all()
    if query:
        stations = stations.filter(
            Q(name__icontains=query) |
            Q(district__icontains=query) |
            Q(city__icontains=query)
        )
    return render(request, 'search_station.html', {'stations': stations, 'query': query})


def report_missingvehicle(request, station_id):
    id = request.session.get('user_id')
    if not id:
        return redirect('login')
    uid = User.objects.get(loginid=id)
    station = Station.objects.get(id=station_id)

    if request.method == 'POST':
        form = MissingVehicleForm(request.POST, request.FILES)
        if form.is_valid():
            b = form.save(commit=False)
            b.userid = uid
            b.stationid = station
            b.save()
            messages.success(request, 'Missing Vehicle Reported Successfully to ' + station.name)
            return redirect('missingvehicle_view')
    else:
        form = MissingVehicleForm()

    return render(request, 'report_missingvehicle.html', {'form': form, 'station': station})


def missingvehicle_view(request):
    user_login_id = request.session.get('user_id')
    if not user_login_id:
        return redirect('login') 
    missing = MissingVehicle.objects.filter(userid__loginid=user_login_id)
    return render(request, 'missingvehicle_view.html',{'missing':missing})

def station_missingvehicle_list(request):
    station_id = request.session.get('station_id')
    if not station_id:
        return redirect('login')
    station = Station.objects.get(loginid=station_id)
    vehicles = MissingVehicle.objects.filter(stationid=station).order_by('-currentdate')
    return render(request, 'station_missingvehicle_view.html', {'station': station, 'vehicles': vehicles})


def found_vehicle(request,id):
    vehicle = get_object_or_404(MissingVehicle, id=id)
    vehicle.status=1
    vehicle.save()
    return redirect('stationmissingvehicle')

def notfound_vehicle(request,id):
    vehicle = get_object_or_404(MissingVehicle, id=id)
    vehicle.status=2
    vehicle.save()
    return redirect('stationmissingvehicle')

def add_alert(request):
    if request.method == 'POST':
        form = AlertForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Alert added successfully!')
            return redirect('add_alert')
    else:
        form = AlertForm()
    return render(request, 'add_alert.html', {'form': form})

