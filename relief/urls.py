from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.landing, name='landing'),
    path('register',views.camp_user,name='register'),
    path('station',views.station_user,name='station'),
    path('vol',views.volunteer_reg,name='vol'),
    path('userpg',views.user_rel,name='userpg'),
    path('vollist',views.vol_list,name='vollist'),
    path('userlist',views.user_list,name='userlist'),
    path('stationlist',views.station_list,name='stationlist'),
    path('camplist',views.camp_list,name='camplist'),
    path('userhome',views.pub_home,name='userhome'),
    path('camphome',views.camp_home,name='camphome'),
    path('stationhome',views.st_home,name='stationhome'),
    path('volunteerhome',views.vol_home,name='volunteerhome'),
    path('login',views.login,name='login'),
    path('logout',views.logout,name='logout'),
    path('refugee',views.refugee_reg,name='refugee'),
    path('refugeelist',views.ref_list,name='refugeelist'),
    path('editref/<int:id>/',views.edit_ref,name='editref'),
    path('deleteref/<int:id>/',views.delete_ref,name='deleteref'),
    path('refsearch',views.search_ref,name='refsearch'),
    path('needsadd',views.camp_needs,name='needsadd'),
    path('needlist',views.need_list,name='needlist'),
    path('editneed/<int:id>/',views.edit_need,name='editneed'),
    path('deleteneed/<int:id>/',views.delete_need,name='deleteneed'),
    path('edituser',views.edit_user,name='edituser'),
    path('editcamp',views.edit_camp,name='editcamp'),
    path('editstation',views.edit_station,name='editstation'),
    path('editvol',views.edit_vol,name='editvol'),
    path('reply/<int:id>/',views.reply_of,name='reply'),
    path('admin',views.adminof,name='admin'),
    path('adneeds',views.ad_needs,name='adneeds'),
    path('volneed',views.vol_need,name='volneed'),
    path('advolneed',views.ad_volneeds,name='advolneed'),
    path('advollist/<int:id>/',views.adminvol_list,name='advollist'),
    path('assign/<int:needid>/<int:volid>/',views.assigned_volunteer,name='assign'),
    path('campassignedvol',views.campvol_list,name='campassignedvol'),
    path('volassigned',views.volunteer_assigned,name='volassigned'),
    path('campvolduty/<int:id>/<int:volaid>/',views.assign_duty,name='campvolduty'),
    path('dutycamp',views.campduty_list,name='dutycamp'),
    path('dutyvol',views.volunteer_dutyassigned,name='dutyvol'),
    path('duty/complete/<int:dutyid>/', views.mark_duty_complete, name='mark_duty_complete'),
    path('fundrequest', views.create_fund_request, name='fundrequest'),
    path('adfund',views.ad_fundrequests,name='adfund'),
    path('adfundapprove/<int:id>/',views.approve_fund,name='adfundapprove'),
    path('userfund',views.user_fund_requests,name='userfund'),
    path('editfund/<int:id>/',views.edit_fundrequest,name='editfund'),
    path('deletefund/<int:id>/',views.delete_fundrequest,name='deletefund'),
    #payment
    path('adminpayment/<int:id>/', views.make_payment, name='adminpayment'),
    path('campcomplaint',views.camp_complaint,name='campcomplaint'),
    path('campcomplaint_view',views.campcomplaint_view,name='campcomplaint_view'),
    path('editcamp_complaint/<int:id>/',views.editcamp_complaint,name='editcamp_complaint'),
    path('deletecamp_complaint/<int:id>/',views.deletecamp_complaint,name='deletecamp_complaint'),
    path('ad_complaints_view',views.ad_complaints_view,name='ad_complaints_view'),
    path('complaint_reply/<int:id>/',views.complaint_reply,name='complaint_reply'),
    path('usercomplaint',views.user_complaint,name='usercomplaint'),
    path('usercomplaint_view',views.usercomplaint_view,name='usercomplaint_view'),
    path('edituser_complaint/<int:id>/',views.edituser_complaint,name='edituser_complaint'),
    path('deleteuser_complaint/<int:id>/',views.deleteuser_complaint,name='deleteuser_complaint'),
    path('volunteercomplaint',views.volunteer_complaint,name='volunteercomplaint'),
    path('volcomplaint_view',views.volunteercomplaint_view,name='volcomplaint_view'),
    path('editvol_complaint/<int:id>/',views.editvol_complaint,name='editvol_complaint'),
    path('deletevol_complaint/<int:id>/',views.deletevol_complaint,name='deletevol_complaint'),
    path('missingperson',views.missing_person,name='missingperson'),
    path('missingperson_view',views.missingperson_view,name='missingperson_view'),
    path('edit_missing/<int:id>/',views.edit_missing,name='edit_missing'),
    path('delete_missing/<int:id>/',views.delete_missing,name='delete_missing'),
    path('edit_missingvehicle/<int:id>/',views.edit_missingvehicle,name='edit_missingvehicle'),
    path('delete_missingvehicle/<int:id>/',views.delete_missingvehicle,name='delete_missingvehicle'),





    path('missingperson_camp',views.camp_missingperson_list,name='missingperson_camp'),
    path('matchedmissingperson_camp/<int:mid>/',views.matching_missing_persons,name='matchedmissingperson_camp'),
    path('confirm/<int:id>/',views.confirm_missing_match,name='confirm'),

    path('noconfirm/<int:id>/',views.confirm_missing_nomatch,name='noconfirm'),
    
    path('station_missingperson_list', views.station_missingperson_list, name='station_missingperson_list'),
    path('missingvehicle_view', views.missingvehicle_view, name='missingvehicle_view'),

    path('found_person/<int:id>/', views.found_person, name='found_person'),
    path('notfound_person/<int:id>/', views.notfound_person, name='notfound_person'),
    path('searchstation', views.search_station, name='searchstation'),
    path('reportmissingvehicle/<int:station_id>/', views.report_missingvehicle, name='report_missingvehicle'),
    path('stationmissingvehicle', views.station_missingvehicle_list, name='stationmissingvehicle'),
    path('found_vehicle/<int:id>/', views.found_vehicle, name='found_vehicle'),
    path('notfound_vehicle/<int:id>/', views.notfound_vehicle, name='notfound_vehicle'),
    path('add_alert', views.add_alert, name='add_alert'),
    path('admin_dash', views.admin_dash, name='admin_dash'),
    path('alert_view', views.alert_view, name='alert_view'),
    path('vol_approve/<int:id>/', views.vol_approve, name='vol_approve'),
    path('vol_reject/<int:id>/', views.vol_reject, name='vol_reject'),
    path('camp_approve/<int:id>/', views.camp_approve, name='camp_approve'),
    path('camp_reject/<int:id>/', views.camp_reject, name='camp_reject'),
    path('station_approve/<int:id>/', views.station_approve, name='station_approve'),
    path('station_reject/<int:id>/', views.station_reject, name='station_reject'),


    







]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
