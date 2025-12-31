from django.db import models
from django.contrib.auth.models import User




class Member(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    membership_type = models.CharField(max_length=50)
    membership_start = models.DateField()
    membership_end = models.DateField()

  

    def __str__(self):
        return self.name


class Trainer(models.Model):
    name = models.CharField(max_length=100)
    specialty = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name


class Session(models.Model):
    title = models.CharField(max_length=100)
    trainer = models.ForeignKey(Trainer, on_delete=models.CASCADE)
    start = models.DateTimeField()
    end = models.DateTimeField()
    room = models.CharField(max_length=50)
    spots_available = models.PositiveIntegerField(default=10)

    def __str__(self):
        return f"{self.title} ({self.start})"
    
class Payment(models.Model):
    user=models.CharField(max_length=100)
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    date=models.DateTimeField()
    description=models.TextField()
    
class YourUserModel(models.Model):
    username=models.CharField(max_length=25)
    email=models.EmailField()
    password=models.CharField()





# # Create your models here.
# class Tweet(models.Model):
#     user=models.ForeignKey(User,on_delete=models.CASCADE)
#     text=models.TextField(max_length=100)
#     photo=models.ImageField(upload_to='photos/',blank=True,null=True)
#     created_at=models.DateTimeField(auto_now_add=True)
#     updated_at=models.DateTimeField(auto_now=True)

#     def __str__(self):
#         return f'{self.user.username} - {self.text[:15]}'




# from django.core.validators import MinValueValidator
# validators=[MinValueValidator(0)]

# class Member(models.Model):
#     name = models.CharField(max_length=100)
#     email = models.EmailField(unique=True)
#     join_date = models.DateTimeField( auto_now_add=True,null=True)
#     membership_plan = models.ForeignKey('Plan', on_delete=models.SET_NULL, null=True)

#     def __str__(self):
#         return self.name

# class Equipment(models.Model):
#     name = models.CharField(max_length=100)
#     purchase_date = models.DateField()
#     price = models.DecimalField(max_digits=10, decimal_places=2)

#     def __str__(self):
#         return self.name

# class Plan(models.Model):
#     name = models.CharField(max_length=50)
#     duration_months = models.PositiveIntegerField(default=1)
#     price = models.DecimalField(max_digits=8, decimal_places=2)

#     def __str__(self):
#         return f"{self.name} ({self.duration_months} months)"


# # class Member(models.Model):
# #     person_id=models.IntegerField()
# #     name=models.CharField(max_length=50)
# #     gender=models.IntegerField()

# # class Plan(models.Model):
# #     name=models.CharField(max_length=100)
# #     duration_days=models.IntegerField()
# #     price=models.IntegerField()


# #     def __str__(self):
# #         return self.name

# # class member(models.Model):
# #     name=models.CharField(max_length=100)
# #     email=models.EmailField()
# #     phone=models.IntegerField()

# #     def __str__(self):
# #         return self.name
    

# # class payment(models.Model):
# #     member=models.CharField()
# #     amount=models.IntegerField()
# #     payment_date=models.DateTimeField()

# #     def __str__(self):
# #         return f"{self.member.name} - {self.amount}"














