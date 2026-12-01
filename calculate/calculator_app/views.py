
from django.shortcuts import render


def cal(request):

    result = None
    error = None

    if request.method == "POST":

        try:
            num1 = float(request.POST.get('num1'))
            num2 = float(request.POST.get('num2'))
            operation = request.POST.get('operation')

            if operation == 'add':
                result = num1 + num2

            elif operation == 'subtract':
                result = num1 - num2

            elif operation == 'multiply':
                result = num1 * num2

            elif operation == 'divide':
                if num2 == 0:
                    error = "Cannot divide by zero"
                else:
                    result = num1 / num2
            elif operation == 'modulus':
                if num2 == 0:
                    error = "cannot perform modulus by zero"
                else:
                    result = num1 % num2

            else:
                error = "Invalid operation"

        except (ValueError, TypeError):
            error = "Please enter valid numbers"

    return render(request, 'calculater.html', {
        'result': result,
        'error': error
    })

