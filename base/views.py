from django.shortcuts import render,redirect
from django.http import HttpResponse,HttpResponseRedirect
from base.models import Activates


# Create your views here.
def main(request):
    # recoads=Activates.objects.filter(is_completed=False)
    context={
        'incomplete':Activates.objects.filter(is_completed=False),
        'complete': Activates.objects.filter(is_completed=True)
        
    }
    return render(request,'main.html',context)

def delete_record(request,pk):
    task=Activates.objects.get(id=pk)
    task.delete()
    return redirect('main')

def completed_record(request,pk):
    task=Activates.objects.get(id=pk)
    task.is_completed=True
    task.save()
    return redirect('main')
   

def incompleted_record(request,pk):
    task=Activates.objects.get(id=pk)
    task.is_completed=False
    task.save()
    return redirect('main')    

def add_record(request):
    if request.method=='POST':
        data=request.POST['task']
        Activates.objects.create(Task=data)
        return redirect('main')
    
def edit_record(request,pk):
    record=Activates.objects.get(id=pk)
    
    if request.method=='POST':
        record.Task=request.POST['message']
        record.save()
        return redirect('main')
    else:
        context={
            
            'task':record
        }
        return render(request,'edit.html',context)


