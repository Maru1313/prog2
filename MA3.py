""" MA3.py

Student: Max Runnfors Larsson
Mail: maxrunf@gmail.com
Reviewed by:
Date reviewed:

"""
import random
import matplotlib.pyplot as plt
import math as m
import concurrent.futures as future
import numpy as np
from statistics import mean 
from time import perf_counter as pc
from functools import reduce
import multiprocessing as mp

def approximate_pi(n): # Ex1
    #n is the number of points
    # Write your code here
    n_c = 0
    x_inside, y_inside = [],[]
    x_outside, y_outside = [],[]

    num_lst = []
    for _ in range(n):
        x = random.uniform(-1,1)
        y = random.uniform(-1,1)
        num_lst.append(x**2+y**2)
        if m.sqrt(x**2+y**2) <= 1:
            n_c +=1
            x_inside.append(x)
            y_inside.append(y)
        else:
            x_outside.append(x)
            y_outside.append(y)
    pi = 4*n_c/n
    
    plt.figure(figsize=(5,5))
    plt.scatter(x_inside,y_inside,color='red')
    plt.scatter(x_outside,y_outside,color='blue')
    plt.title(f"n={n}, pi approximation")
    plt.legend()
    plt.show()
    return pi

def sphere_volume(n, d): #Ex2, approximation
    #n is the number of points
    # d is the number of dimensions of the sphere 
    sq_dist = (sum(map(lambda x: x**2, [random.uniform(-1,1) for _ in range(d)])) for _ in range(n))
    n_in = sum(1 for _ in filter(lambda dist: dist <= 1, sq_dist))
    V_d = 2**d*n_in/n
    print(V_d)
    return V_d

def hypersphere_exact(n,d): #Ex2, real value
     #n is the number of points
    # d is the number of dimensions of the sphere 
    V_d = m.pi**(d/2)/m.gamma(d/2+1)
    print(V_d)
    return V_d

#Ex3: parallel code - parallelize for loop
def sphere_volume_parallel1(n,d,np=10):
      #n is the number of points
    # d is the number of dimensions of the sphere
    #np is the number of processes
    with future.ProcessPoolExecutor() as ex:
        futures = [ex.submit(sphere_volume, n,d) for _ in range(np)]
        res = [f.result() for f in futures]
    V = mean(res)
    return V

#Ex4: parallel code - parallelize actual computations by splitting data
def sphere_volume_parallel2(n,d,np=10):
    #n is the number of points
    # d is the number of dimensions of the sphere
    #np is the number of processes
    n_new = n // np
    with future.ProcessPoolExecutor() as ex:
        futures = [ex.submit(sphere_volume, n_new, d) for _ in range(np)]
        res = [f.result() for f in futures]
    V = mean(res)
    return V
    
def main():
    #Ex1
    dots = [1000, 10000, 100000]
    for n in dots:
        approximate_pi(n)
    #Ex2
    n = 100000
    d = 2
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(n,d)}")

    n = 100000
    d = 11
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(n,d)}")

    #Ex3
    n = 100000
    d = 11
    start = pc()
    for y in range(10):
        sphere_volume(n,d)
    stop = pc()
    print(f"Ex3: Sequential time of {d} and {n}: {stop-start}")
    print("What is parallel time?")

    #Ex4
    n = 1000000
    d = 11
    start = pc()
    sphere_volume(n,d)
    stop = pc()
    print(f"Ex4: Sequential time of {d} and {n}: {stop-start}")
    print("What is parallel time?")

    
    

if __name__ == '__main__':
	main()
