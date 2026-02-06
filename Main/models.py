from django.db import models

# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name
    

class Appointment(models.Model):
    DEPARTMENTS = [
        ('cardiology', 'Cardiology'),
        ('neurology', 'Neurology'),
        ('orthopedics', 'Orthopedics'),
        ('pediatrics', 'Pediatrics'),
        ('dermatology', 'Dermatology'),
        ('general_medicine', 'General Medicine'),
    ]
    DOCTORS = [
        ('david_thompson', 'Dr. David Thompson'),
        ('emily_williams', 'Dr. Emily Williams'),
        ('raj_patel', 'Dr. Raj Patel'),
        ('lisa_chen', 'Dr. Lisa Chen'),
        ('michael_martinez', 'Dr. Michael Martinez'),
        ('sarah_johnson', 'Dr. Sarah Johnson'),
    ]

    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField( max_length=20)
    department = models.CharField(
        max_length=50,
        choices=DEPARTMENTS,
        null=True,
        blank=True
    )
    doctor = models.CharField(
        max_length=50,
        choices=DOCTORS,
        null=True,
        blank=True
    )

    date = models.DateField(null=True, blank=True)
    message = models.TextField(default="", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)



    def __str__(self):
        return self.name




    # class Service(models.Model):

