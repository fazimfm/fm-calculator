
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Calculation

def login_view(request):
    if request.user.is_authenticated:
        return redirect('calculator')
    
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('calculator')
        else:
            error = "Invalid username or password"
    
    return render(request, 'login.html', {'error': error})

@login_required
def calculator_view(request):
    result = None
    
    if request.method == 'POST':
        try:
            num1 = float(request.POST.get('num1', 0))
            num2 = float(request.POST.get('num2', 0))
            operation = request.POST.get('operation')

            if operation == 'add':
                result = num1 + num2
            elif operation == 'subtract':
                result = num1 - num2
            elif operation == 'multiply':
                result = num1 * num2
            elif operation == 'divide':
                if num2 == 0:
                    result = "Cannot divide by zero"
                else:
                    result = num1 / num2
            
            # Save calculation to database (only save valid numeric results)
            if result is not None and result != "Cannot divide by zero":
                Calculation.objects.create(
                    user=request.user,
                    num1=num1,
                    num2=num2,
                    operation=operation,
                    result=str(result)
                )
                
        except (ValueError, TypeError):
            result = "Invalid input"
    
    history = Calculation.objects.filter(user=request.user).order_by('-created_at')[:2]
    
    return render(request, 'calculator.html', {'result': result, 'history': history})

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')