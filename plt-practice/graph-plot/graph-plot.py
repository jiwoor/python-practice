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

cfs = tuple(map(int, input("Enter the coefficients of the polynomial (highest degree first): ").split(',')))
bounds = input("Enter x-bounds: ").split(',')
xi = float(bounds[0])
xf = float(bounds[1])
polynomial_plot(*cfs, xi=xi, xf=xf)