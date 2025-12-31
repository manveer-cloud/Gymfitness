# from django.shortcuts import render,redirect,get_object_or_404
# from django.http import HttpResponse
# # from .models import Tweet
# # from .forms import Tweetform,UserRegistrationForm
# from django.views import View
# from django.contrib.auth.decorators import login_required
# from django.contrib.auth import login
# from . import MemberForm, EquipmentForm, PlanForm
# Create your views here.

# def index(request):
#     return render(request,'index.html')

# def layout(request):
#     return render(request, 'layout.html')

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Member, Trainer, Session,Payment
from .forms import MemberForm, TrainerForm, SessionForm,UserCreationForm,Registration
from django.utils import timezone
from django.contrib.auth import login
# from .forms import SignUpForm

# def register(request):
#     if request.method == 'POST':
#         form=UserCreationForm(request.POST)
#         if form.is_valid():
#             user=form.save()
#             return redirect('login')
#     else:
#         form=UserCreationForm()
#         return render(request,"registration/register.html",{'form:form'})
                            
def register(request):
    if request.method == 'POST':
        form = Registration(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # auto-login after signup
            messages.success(request, "Welcome! Your account has been created.")
            return redirect('dashboard')
    else:
        form = Registration()
    return render(request, 'registration/register.html', {'form': form})



@login_required
def dashboard(request):
    stats = {
        'active_members': Member.objects.filter(membership_end__gte=timezone.now().date()).count(),
        'trainers': Trainer.objects.count(),
        'sessions_today': Session.objects.filter(start__date=timezone.now().date()).count(),
    }
    upcoming = Session.objects.order_by('start')[:5]
    return render(request, 'dashboard.html', {'stats': stats, 'upcoming': upcoming})

# Members
@login_required
def members_list(request):
    members = Member.objects.all()
    return render(request, 'members_list.html', {'page_obj': members})

@login_required
def member_create(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Member added successfully!")
            return redirect('members_list')
    else:
        form = MemberForm()
    return render(request, 'member_form.html', {'form': form})

@login_required
def member_update(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            messages.success(request, "Member updated successfully!")
            return redirect('members_list')
    else:
        form = MemberForm(instance=member)
    return render(request, 'member_form.html', {'form': form})

@login_required
def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)
    member.delete()
    messages.warning(request, "Member deleted.")
    return redirect('members_list')

# Trainers
@login_required
def trainers_list(request):
    trainers = Trainer.objects.all()
    return render(request, 'trainers_list.html', {'trainers': trainers})

@login_required
def trainer_create(request):
    form = TrainerForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Trainer added successfully!")
        return redirect('trainers_list')
    return render(request, 'trainer_form.html', {'form': form})

def trainer_update(request):
    trainer = get_object_or_404(Trainer, )
    if request.method == 'POST':
        form = TrainerForm(request.POST,instance=trainer)
        if form.is_valid():
            form.save()
            messages.success(request,"tariner has been updated successfully")
            return redirect('trainers_list')
    else:
        form =TrainerForm(instance=Trainer)    
    return redirect(request,"trainer_form.html", {'form': form} )


def trainer_delete(request):
    trainer=get_object_or_404(Trainer)
    trainer.delete()
    messages.warning(request,'trainer deleted.')
    return redirect ('trainers_list')


# Sessions
@login_required
def schedule(request):
    week = []  # build week context
    return render(request, 'schedule.html', {'week': week})

@login_required
def session_create(request):
    form = SessionForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Session created successfully!")
        return redirect('schedule')
    return render(request, 'session_form.html', {'form': form})



# def signup(request):
#     if request.method == 'POST':
#         form = SignUpForm(request.POST)
#         if form.is_valid():
#             user = form.save()
#             login(request, user)  # auto-login after signup
#             messages.success(request, "Welcome! Your account has been created.")
#             return redirect('dashboard')
#     else:
#         form = SignUpForm()
#     return render(request, 'registration/signup.html', {'form': form})










# def tweet_list(request):
#     Tweet=Tweet.objects.all()
#     return render(request,'tweet_list.html')

# def tweet_create(request):
#     if request.method=="POST":
#         form=Tweetform(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('tweet_list')
#     else:
#         form=Tweetform()

#     return render(request,"tweet_form.html",{'form':form})

# @login_required     
# def tweet_edit(request,tweet_id):
#     tweet= get_object_or_404(tweet,pk=tweet_id,user=request.user)
#     if request.method=='POST':
#         form=Tweetform(request.POST,instance=tweet)
#         if form.is_valid():
#             form.save()
#             return redirect('tweet_list')
#     else:
#         form=Tweetform(instace=tweet)

#     return render(request,"tweet_form.html",{'form':form})
# @login_required
# def tweet_delete(request,tweet_id):
#     tweet=get_object_or_404(tweet,pk=tweet_id,user=request.user)
#     if request.method=='POST':
#         tweet.delete()
#         return redirect('tweet_list')
#     return render(request,"tweet_confirm_delete.html",{'tweet':tweet})

# def register(request):
#     if request.method == "POST":
#         form = UserRegistrationForm(request.POST)
#         if form.is_valid():
#             user = form.save(commit=False)
#             user.set_password(form.cleaned_data['password1'])
#             user.save()
#             login(request, user)
#             return redirect('tweet_list')
#     else:
#         form = UserRegistrationForm()

#     return render(request, "registration/register.html", {'form': form})    



        





# # Member CRUD
# def member_list(request):
#     members = Member.objects.all()
#     return render(request, 'gym/member_list.html', {'members': members})

# def member_create(request):
#     if request.method == 'POST':
#         form = MemberForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('member_list')
#     else:
#         form = MemberForm()
# #     return render(request, 'gym/member_form.html', {'form': form})

# def member_edit(request, pk):
#     member = get_object_or_404(Member, pk=pk)
#     if request.method == 'POST':
#         form = MemberForm(request.POST, instance=member)
#         if form.is_valid():
#             form.save()
#             return redirect('member_list')
#     else:
#         form = MemberForm(instance=member)
#     return render(request, 'gym/member_form.html', {'form': form})

# def member_delete(request, pk):
#     member = get_object_or_404(Member, pk=pk)
#     member.delete()
#     return redirect('member_list')

# # class gymproject(View):
# #     def get(self,request):
# #         return render(request,'gymproject.html')
    
# # class Home(View):
# #     def get(self,request):
# #         return render(request,"Home.html")
    
# # class Register(View):
# #     def get(self,request):
# #         return render(request,"Register.html")

# # class home(View):
# #     def get(self,request):
# #         return HttpResponse("hello class based view")
        
# # class index(View):
# #     def get(self,request):
# #         return HttpResponse("I am the greaStest in the world")
    
# # class my_name(View):
# #     def get(self,request):
# #         return HttpResponse("hello manveer happy and rich man")
    
# # class manu1(View):
# #     def get(self,request):
# #         return render(request,"create.html")
    
# # class manveer(View):
# #     def get(self,request):
# #         form = ContactForm()
# #         return render(request,"create.html", {'form': form})



# # def home(request):
# #     members=member.objects.all()
# #     return render(request,"home.html",)

# # def create_form(request):
# #     return render(request,"create.html")


# # def create_form(request):
# #     if request.method == "POST":
# #         id=request.POST.get("id")
# #         name=request.POST.get("name")
# #         gender=request.POST.get("gender")


# #         if id and name and gender:
# #             Member.objects.create()