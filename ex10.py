

def celcius_to_fahren(temperatura):
    fahrenheit = (temperatura * 1.8) + 32

    return fahrenheit

def fahrenheit_to_celcius(temperatura):
    celcius = (temperatura - 32) * 5/9

    return celcius


celcius_to_fahren(5)
celcius_to_fahren(30)