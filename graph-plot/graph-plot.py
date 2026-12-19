# Polynomial graph plotter
import matplotlib.pyplot as plt

# def linear_plot(m, b, xi, xf, cont=False, dx=1, color='b'):
#     xlist = []
#     ylist = []
#     x = xi
#     if cont:
#         xlist.append(xi)
#         ylist.append(m*x + b)
#         xlist.append(xf)
#         ylist.append(m*xf + b)
#         plt.plot(xlist, ylist, f'{color}-')
#     else:
#         while x <= xf:
#             xlist.append(x)
#             ylist.append(m*x + b)
#             x += dx
#         plt.plot(xlist, ylist, f'{color}o')
#     plt.show()

# def quad_plot_abc(a, b, c, xi, xf, cont=False, dx=0.5, color='b'):
#     xlist = []
#     ylist = []
#     x = xi
#     while x <= xf:
#         xlist.append(x)
#         ylist.append(a*x**2 + b*x + c)
#         x += dx
#     line = '-' if cont else 'o'
#     plt.plot(xlist, ylist, f'{color}{line}') 
#     plt.show()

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