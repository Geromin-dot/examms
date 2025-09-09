from django.db import models

# Create your models here.

class StudentRecord(models.Model):
	student_id = models.CharField(max_length = 13, unique=True)
	full_name = models.CharField(max_length = 200)
	course = models.CharField(max_length = 50)
	year_level = models.CharField(max_length = 12)
	date_added = models.DateField(max_length = 150)

	def __str__(self):
		return f"{self.full_name} ({self.student_id})"
