# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Amir Abbas Rahimi

import numpy as np

def F1(x):
    return np.sum(x**2)

def F2(x):
    return np.sum(np.abs(x))+np.prod(np.abs(x))

def F3(x):
    x = np.asarray(x)
    cumsum = np.cumsum(x)
    return np.sum(cumsum ** 2)

def F4(x):
    x = np.asarray(x)
    return np.max(np.abs(x))

#rosenbrock
def F5(x):
    return np.sum(100 * (x[1:] - x[:-1]**2)**2 + (1 - x[:-1])**2)

def F6(x):
    x = np.asarray(x)
    return np.sum(np.floor(x + 0.5) ** 2)

def F7(x):
    x = np.asarray(x)
    n = np.arange(1, len(x) + 1)
    return np.sum(n * (x ** 4)) + np.random.rand()

def F8(x):
    return -np.sum(x * np.sin(np.sqrt(np.abs(x))))


#rastrigin
def F9(x):
    return 10 * len(x) + np.sum(x**2 - 10 * np.cos(2 * np.pi * x))

#ackley
def F10(x):
    a = 20
    b = 0.2
    c = 2 * np.pi
    sum1 = np.sum(x**2)
    sum2 = np.sum(np.cos(c * x))
    term1 = -a * np.exp(-b * np.sqrt(sum1 / len(x)))
    term2 = -np.exp(sum2 / len(x))
    return term1 + term2 + a + np.exp(1)

def F11(x):
    x = np.asarray(x)
    i = np.arange(1, len(x) + 1)
    sum_term = np.sum(x ** 2) / 4000
    prod_term = np.prod(np.cos(x / np.sqrt(i)))
    return sum_term - prod_term + 1

def u1(x, a=10, k=100, m=4):
    return np.where(x > a, k * (x - a)**m,
           np.where(x < -a, k * (-x - a)**m, 0))

def F12(x):
    x = np.asarray(x)
    n = len(x)
    y = 1 + (x + 1) / 4

    term1 = 10 * np.sin(np.pi * y[0])**2
    term2 = np.sum((y[:-1] - 1)**2 * (1 + 10 * np.sin(np.pi * y[1:])**2))
    term3 = (y[-1] - 1)**2
    penalty = np.sum(u1(x))
    
    return (np.pi / n) * (term1 + term2 + term3) + penalty

def u2(x, a=5, k=100, m=4):
    return np.where(x > a, k * (x - a)**m,
           np.where(x < -a, k * (-x - a)**m, 0))

def F13(x):
    x = np.asarray(x)
    n = len(x)
    term1 = np.sin(3 * np.pi * x[0])**2
    term2 = np.sum((x[:-1] - 1)**2 * (1 + np.sin(3 * np.pi * x[1:])**2))
    term3 = (x[-1] - 1)**2 * (1 + np.sin(2 * np.pi * x[-1])**2)
    penalty = np.sum(u2(x))
    return 0.1 * (term1 + term2 + term3) + penalty

def F14(x):
    aS = [
        [
            -32, -16, 0, 16, 32,
            -32, -16, 0, 16, 32,
            -32, -16, 0, 16, 32,
            -32, -16, 0, 16, 32,
            -32, -16, 0, 16, 32,
        ],
        [
            -32, -32, -32, -32, -32,
            -16, -16, -16, -16, -16,
            0, 0, 0, 0, 0,
            16, 16, 16, 16, 16,
            32, 32, 32, 32, 32,
        ],
    ]
    aS = np.asarray(aS)
    bS = np.zeros(25)
    v = np.array(x)
    for i in range(0, 25):
        H = v - aS[:, i]
        bS[i] = np.sum((np.power(H, 6)))
    w = np.arange(1, 26)
    o = ((1.0 / 500) + np.sum(1.0 / (w + bS))) ** (-1)
    return o


def F15(L):
    aK = [
        0.1957, 0.1947, 0.1735, 0.16, 0.0844, 0.0627,
        0.0456, 0.0342, 0.0323, 0.0235, 0.0246,
    ]
    bK = [0.25, 0.5, 1, 2, 4, 6, 8, 10, 12, 14, 16]
    aK = np.asarray(aK)
    bK = np.asarray(bK)
    bK = 1 / bK
    fit = np.sum(
        (aK - ((L[0] * (bK ** 2 + L[1] * bK)) / (bK ** 2 + L[2] * bK + L[3]))) ** 2
    )
    return fit


def F16(L):
    o = (
        4 * (L[0] ** 2)
        - 2.1 * (L[0] ** 4)
        + (L[0] ** 6) / 3
        + L[0] * L[1]
        - 4 * (L[1] ** 2)
        + 4 * (L[1] ** 4)
    )
    return o


def F17(L):
    o = (
        (L[1] - (L[0] ** 2) * 5.1 / (4 * (np.pi ** 2)) + 5 / np.pi * L[0] - 6)
        ** 2
        + 10 * (1 - 1 / (8 * np.pi)) * np.cos(L[0])
        + 10
    )
    return o


def F18(L):
    o = (
        1
        + (L[0] + L[1] + 1) ** 2
        * (
            19
            - 14 * L[0]
            + 3 * (L[0] ** 2)
            - 14 * L[1]
            + 6 * L[0] * L[1]
            + 3 * L[1] ** 2
        )
    ) * (
        30
        + (2 * L[0] - 3 * L[1]) ** 2
        * (
            18
            - 32 * L[0]
            + 12 * (L[0] ** 2)
            + 48 * L[1]
            - 36 * L[0] * L[1]
            + 27 * (L[1] ** 2)
        )
    )
    return o


# map the inumpyuts to the function blocks
def F19(L):
    aH = [[3, 10, 30], [0.1, 10, 35], [3, 10, 30], [0.1, 10, 35]]
    aH = np.asarray(aH)
    cH = [1, 1.2, 3, 3.2]
    cH = np.asarray(cH)
    pH = [
        [0.3689, 0.117, 0.2673],
        [0.4699, 0.4387, 0.747],
        [0.1091, 0.8732, 0.5547],
        [0.03815, 0.5743, 0.8828],
    ]
    pH = np.asarray(pH)
    o = 0
    for i in range(0, 4):
        o = o - cH[i] * np.exp(-(np.sum(aH[i, :] * ((L - pH[i, :]) ** 2))))
    return o


def F20(L):
    aH = [
        [10, 3, 17, 3.5, 1.7, 8],
        [0.05, 10, 17, 0.1, 8, 14],
        [3, 3.5, 1.7, 10, 17, 8],
        [17, 8, 0.05, 10, 0.1, 14],
    ]
    aH = np.asarray(aH)
    cH = [1, 1.2, 3, 3.2]
    cH = np.asarray(cH)
    pH = [
        [0.1312, 0.1696, 0.5569, 0.0124, 0.8283, 0.5886],
        [0.2329, 0.4135, 0.8307, 0.3736, 0.1004, 0.9991],
        [0.2348, 0.1451, 0.3522, 0.2883, 0.3047, 0.6650],
        [0.4047, 0.8828, 0.8732, 0.5743, 0.1091, 0.0381],
    ]
    pH = np.asarray(pH)
    o = 0
    for i in range(0, 4):
        o = o - cH[i] * np.exp(-(np.sum(aH[i, :] * ((L - pH[i, :]) ** 2))))
    return o




def F21(x):
    aSH = np.array([
        [4,1,8,6,3,2,5,8,6,7],
        [4,1,8,6,7,9,5,1,2,3.6],
        [4,1,8,6,3,2,3,8,6,7],
        [4,1,8,6,7,9,3,1,2,3.6]
    ])
    cSH = np.array([0.1,0.2,0.2,0.4,0.4,0.6,0.3,0.7,0.5,0.5])

    x = np.asarray(x)
    fit = 0.0
    for i in range(5):
        v = x - aSH[:, i]
        fit -= 1.0 / (np.sum(v**2) + cSH[i])
    return fit

def F22(x):
    aSH = np.array([
        [4,1,8,6,3,2,5,8,6,7],
        [4,1,8,6,7,9,5,1,2,3.6],
        [4,1,8,6,3,2,3,8,6,7],
        [4,1,8,6,7,9,3,1,2,3.6]
    ])
    cSH = np.array([0.1,0.2,0.2,0.4,0.4,0.6,0.3,0.7,0.5,0.5])

    x = np.asarray(x)
    fit = 0.0
    for i in range(7):
        v = x - aSH[:, i]
        fit -= 1.0 / (np.sum(v**2) + cSH[i])
    return fit

def F23(x):
    aSH = np.array([
        [4,1,8,6,3,2,5,8,6,7],
        [4,1,8,6,7,9,5,1,2,3.6],
        [4,1,8,6,3,2,3,8,6,7],
        [4,1,8,6,7,9,3,1,2,3.6]
    ])
    cSH = np.array([0.1,0.2,0.2,0.4,0.4,0.6,0.3,0.7,0.5,0.5])

    x = np.asarray(x)
    fit = 0.0
    for i in range(10):
        v = x - aSH[:, i]
        fit -= 1.0 / (np.sum(v**2) + cSH[i])
    return fit




def get_benchmark(name):
    dim = 30
    if name == "F1":
        f = F1
        lb = -100
        ub = 100
    elif name == "F2":
        f = F2
        lb = -10
        ub = 10
    elif name == "F3":
        f = F3
        lb = -100
        ub = 100
    elif name == "F4":
        f = F4
        lb = -100
        ub = 100
    elif name == "F5":
        f = F5
        lb = -30
        ub = 30
    elif name == "F6":
        f = F6
        lb = -100
        ub = 100
    elif name == "F7":
        f = F7
        lb = -1.28
        ub = 1.28
    elif name == "F8":
        f = F8
        lb = -500
        ub = 500
    elif name == "F9":
        f = F9
        lb = -5.12
        ub = 5.12
    elif name == "F10":
        f = F10
        lb = -32.768
        ub = 32.768
    elif name == "F11":
        f = F11
        lb = -600
        ub = 600
    elif name == "F12":
        f = F12
        lb = -50
        ub = 50
    elif name == "F13":
        f = F13
        lb = -50
        ub = 50
    elif name == "F14":
        f = F14
        lb = -65.536
        ub = 65.536
        dim = 2
    elif name == "F15":
        f = F15
        lb = -5
        ub = 5
        dim = 4
    elif name == "F16":
        f = F16
        lb = np.array([-3.0, -2.0])
        ub = np.array([3.0, 2.0])
        dim = 2
    elif name == "F17":
        f = F17
        lb = np.array([-5.0, 0.0])
        ub = np.array([10.0, 15.0])
        dim = 2
    elif name == "F18":
        f = F18
        lb = -2
        ub = 2
        dim = 2
    elif name == "F19":
        f = F19
        lb = 0
        ub = 1
        dim = 3
    elif name == "F20":
        f = F20
        lb = 0
        ub = 1
        dim = 6
    elif name == "F21":
        f = F21
        lb = 0
        ub = 10
        dim = 4
    elif name == "F22":
        f = F22
        lb = 0
        ub = 10
        dim = 4
    elif name == "F23":
        f = F23
        lb = 0
        ub = 10
        dim = 4
    else:
        raise ValueError("Unknown benchmark function")
    return f, lb, ub, dim