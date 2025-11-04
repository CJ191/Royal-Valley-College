from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate,login as auth_login,logout
from django.http import HttpResponse
from django.template import loader
from school_app.models import *

# Create your views here.

def index(request):
    return render (request,'index.html')

def log_in(request):
    if request.method == 'GET':
        return render(request,'login.html')
    else:
        uname = request.POST['uname']
        pswd = request.POST['pswd']
        user = authenticate(request,username=uname,password=pswd)
        if user is not None and user.user_type == 'Student' and user.is_active==True:
            auth_login(request,user)
            request.session['studid'] = user.id
            request.session['fname'] = user.first_name
            request.session['lname'] = user.last_name
            return render(request,'student.html', {'firstname': user.first_name, 'lastname': user.last_name})
        elif user is not None and user.is_superuser ==True:
            auth_login(request,user)
            request.session['adminid'] = user.id
            return render(request,'admin.html')
        elif user is not None and user.user_type == 'Teacher' and user.is_active==True:
            auth_login(request,user)
            request.session['teachid'] = user.id
            request.session['fname'] = user.first_name
            request.session['lname'] = user.last_name
            return render(request,'teacher.html', {'firstname': user.first_name, 'lastname': user.last_name})
        else:
            return render(request,'login.html')
        
def sign_up(request):
    if request.method == 'GET':
        dep = Department.objects.all()
        return render(request,'registration.html',{'dep':dep})
    else:
        f = request.POST['fname']
        l = request.POST['lname']
        a = request.POST['age']
        e = request.POST['email']
        ph = request.POST['phone']
        u = request.POST['uname']
        p = request.POST['pswd']
        d = request.POST['dept']
        ut = request.POST['utype']
        q = request.POST['qauli']

        user_data =User.objects.create_user(first_name = f,
                                            last_name = l,
                                            email = e,
                                            user_type=ut,
                                            username = u,
                                            password = p,
                                            is_active = False )
        user_data.save()

        if ut == 'Student':
            stud_data=Students.objects.create(
                age=a,
                phone=ph,
                qualification=q,
                department_id_id=d,
                stud_id_id=user_data.id

            )

            stud_data.save()

        elif ut == 'Teacher':
            teach_data=Teachers.objects.create(
                age=a,
                phone=ph,
                qualification=q,
                department_id_id=d,
                teacher_id_id=user_data.id
            )
            
            teach_data.save()

        return render(request,'index.html')
    
def admin(request):
    return render(request,'admin.html')

def depart(request):
    return render(request,'department.html')

def view_depart(request):
    data = Department.objects.all()
    return render(request,'view_depart.html',{'data':data})

def add_depart(request):
    if request.method == 'GET':
        return render(request,'add_depart.html')
    else:
        dep = request.POST['dept']

        data = Department.objects.create(department_name = dep)
        data.save()
        return HttpResponse("<script>window.alert('Successfully Added');window.location.href='/add_dept/'</script>")

def remove_depart(request, id):
    depart = Department.objects.get(id=id)
    depart.delete()
    return HttpResponse("<script>window.alert('Successfully Removed');window.location.href='/view_dept/'</script>")

def log_out(request):
    logout(request)
    request.session.flush()
    return redirect(log_in)

def admin_teach(request):
    return render(request,'admin_teach.html')

def admin_view_teach(request):
    data = Teachers.objects.filter(teacher_id__is_active=True)
    return render(request,'admin_view_teach.html',{'data':data})

def admin_add_teach(request):
    data = Teachers.objects.filter(teacher_id__is_active=False)
    return render(request,'admin_add_teach.html',{'data':data})

def approve_teach(request,id):
    data = Teachers.objects.get(id=id)
    teacher = data.teacher_id
    teacher.is_active = True
    teacher.save()
    return redirect('admin_add_teach')

def admin_stud(request):
    return render(request,'admin_stud.html')

def admin_view_stud(request):
    data = Students.objects.filter(stud_id__is_active=True)
    return render(request,'admin_view_stud.html',{'data':data})

def admin_add_stud(request):
    data = Students.objects.filter(stud_id__is_active=False)
    return render(request,'admin_add_stud.html',{'data':data})

def approve_stud(request,id):
    data = Students.objects.get(id=id)
    student = data.stud_id
    student.is_active = True
    student.save()
    return redirect('admin_add_stud')

def student(request):
    firstname = request.session.get('fname', 'Student')
    lastname = request.session.get('lname', 'Student')
    return render(request, 'student.html', {'firstname': firstname, 'lastname': lastname})

def stud_view(request):
    if request.method == 'GET':
        stud_id = request.session.get('studid')
        if stud_id:
            user = User.objects.get(id=stud_id)
            stud = Students.objects.get(stud_id=user.id)
            firstname = request.session.get('fname', 'Student')
            lastname = request.session.get('lname', 'Student')
            return render(request, 'stud_view.html', {'user': user, 'stud': stud, 'firstname': firstname, 'lastname': lastname})
        else:
            return redirect('log_in')
        
def stud_edit(request):
    if request.method == 'GET':
        stud = request.session.get('studid')
        userdata=User.objects.get(id=stud)
        data=Students.objects.get(stud_id=userdata.id)
        return render(request,'stud_edit.html',{'stud':data,'user':userdata})

def stud_update(request,ids):
    stud =Students.objects.get(id=ids)
    sid = stud.stud_id
    user=User.objects.get(id=sid.id)
    user.first_name=request.POST.get('fname')
    user.last_name=request.POST.get('lname')
    user.email=request.POST.get('email')
    stud.age=request.POST.get('age')
    stud.phone=request.POST.get('phone')
    stud.qualification=request.POST.get('qualification')
    user.save()
    stud.save()
    return redirect('stud_view')

def teacher(request):
    firstname = request.session.get('fname','Teacher')
    lastname = request.session.get('lname','Teacher')
    return render(request,'teacher.html',{'firstname':firstname,'lastname':lastname})

def teach_view(request):
    if request.method == 'GET':
        teach_id = request.session.get('teachid')
        if teach_id:
            user = User.objects.get(id=teach_id)
            teach = Teachers.objects.get(teacher_id=user.id)
            firstname = request.session.get('fname', 'Teacher')
            lastname = request.session.get('lname', 'Teacher')
            return render(request, 'teach_view.html', {'user': user,'teach': teach,'firstname': firstname,'lastname': lastname
            })
        else:
            return redirect('log_in')

def teach_edit(request):
    if request.method == 'GET':
        teach = request.session.get('teachid')
        userdata=User.objects.get(id=teach)
        data=Teachers.objects.get(teacher_id=userdata.id)
        return render(request,'teach_edit.html',{'teach':data,'user':userdata})
    
def teach_update(request,ids):
    teach =Teachers.objects.get(id=ids)
    tid = teach.teacher_id
    user=User.objects.get(id=tid.id)
    user.first_name=request.POST.get('fname')
    user.last_name=request.POST.get('lname')
    user.email=request.POST.get('email')
    teach.age=request.POST.get('age')
    teach.phone=request.POST.get('phone')
    teach.qualification=request.POST.get('qualification')
    user.save()
    teach.save()
    return redirect('teach_view')

def teach_view_stud(request):
    teach = Teachers.objects.filter(teacher_id = request.user).first()
    stud = Students.objects.none()

    if teach:
        stud = Students.objects.filter(department_id = teach.department_id)
        return render(request,'teach_view_stud.html',{'stud':stud})
                