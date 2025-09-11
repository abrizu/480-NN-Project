import numpy as np 
import matplotlib.pyplot as plt

def relu(x): # activation function
    return np.maximum(0, x)

def relu_derivative(x): # backpropagation
    return np.where(x > 0, 1, 0)

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def sigmoid_derivative(x):
    return x * (1 - x)