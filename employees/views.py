from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Employee
from .forms import EmployeeForm

def employee_list(request):
    search_query = request.GET.get('q', '')
    if search_query:
        employees = Employee.objects.filter(first_name__icontains=search_query) | \
                    Employee.objects.filter(last_name__icontains=search_query) | \
                    Employee.objects.filter(department__icontains=search_query)
    else:
        employees = Employee.objects.all().order_by('id')

    context = {
        'employees': employees,
        'search_query': search_query,
    }
    return render(request, 'employees/employee_list.html', context)

def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    return render(request, 'employees/employee_detail.html', {'employee': employee})

def employee_create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'employees/employee_form.html', {'form': form, 'title': 'Add Employee'})

def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'employees/employee_form.html', {'form': form, 'title': 'Edit Employee'})

def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')
    return render(request, 'employees/employee_confirm_delete.html', {'employee': employee})
