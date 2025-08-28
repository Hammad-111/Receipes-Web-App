from django.shortcuts import render

def  home(request):

    about=[
        {'name': 'Hammad Javed', 'Marks': 49,'Phone':  923017891391, 'Email':  'hammadjaveed21@gmail.com','GitHub':  'https://github.com/Hammad-111'},
        {'name': 'Dawood Javed', 'Marks': 69,'Phone':  923017891392, 'Email':  'Dawoodjaveed21@gmail.com','GitHub':  'https://github.com/Dawood-111'},
        {'name': 'Waleed Javed', 'Marks': 59, 'Phone':  923017891393, 'Email':  'Waleedjaveed21@gmail.com','GitHub':  'https://github.com/Waleed-111'},
    ]


    return render(request,"index.html", context={'about': about})