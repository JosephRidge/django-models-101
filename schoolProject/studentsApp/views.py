from django.shortcuts import render
from .models import Course, Student

# Create your views here.
def home(request):
    students = Student.objects.all() # give me all the data => READ operation
    context={"students": students}
    return render(request, 'studentApp/home.html', context)

def readStudent(request, pk):
    student = Student.objects.get(id=pk)
    context ={ "student": student}
    return  render(request, 'studentApp/student_details.html', context)
 