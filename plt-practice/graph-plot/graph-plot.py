# Polynomial graph plotter
import matplotlib.pyplot as plt

def polynomial_plot(*args, xi=-10, xf=10, cont=True, dx=0.01, color='b'):
    xlist = []
    ylist = []
    x = xi
    power = len(args)-1
    while x <= xf:
        result = 0
        for p, cf in enumerate(args): # coefficient
            result += cf*x**(power-p)
        xlist.append(x)
        ylist.append(result)
        x += dx
    line = '-' if cont else 'o'
    plt.plot(xlist, ylist, f'{color}{line}') 
    plt.show()

polynomial_plot(1, 2, 0, 4)