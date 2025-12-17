from django.shortcuts import render,redirect
from .models import blogInfo
from .forms import BlogForm
# Create your views here.
def create(request):
    if request.method == 'POST':
        frm = BlogForm(request.POST)  
        if frm.is_valid():
            frm.save()  # saves model automatically 
            return redirect('list')           
    else:
        frm = BlogForm()  # empty form for GET request
    return render(request, 'create.html', {'frm': frm}) #blank form


def list(request):
    posts = blogInfo.objects.all() 
    # fetching all data from db
    return render(request, 'list.html', {'posts': posts})

def delete(request, id):
    instance =blogInfo.objects.get(id=id)
    instance.delete()
    blogs_set=blogInfo.objects.all()
    return render (request,'list.html',{'posts':blogs_set})


def edit(request, id):
    instanceToBeEdited = blogInfo.objects.get(id=id)
    if request.method == 'POST':
        frm = BlogForm(request.POST,instance=instanceToBeEdited)
        if frm.is_valid():
            frm.save()
            return redirect('list')  # redirect back to list page after saving
    else:
        frm = BlogForm(instance=instanceToBeEdited)
    return render(request, 'create.html', {'frm': frm})
