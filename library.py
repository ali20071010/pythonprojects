
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import scipy
from scipy.stats import norm
from PIL import Image
from scipy.signal import convolve2d
from scipy.datasets import ascent 

im = Image.open('lena.jpeg')
gray = np.mean(im , axis=2)

Hx = np.array([
    [1 , 0 , -1],
    [2 , 0 , -2],
    [1 , 0 , -1],

])

Hy = np.array([
    [1 , 2 , 1],
    [0 , 0 , 0],
    [-1 , -2 , -1],

])

Gx = convolve2d(gray , Hx , mode ='same' , boundary = 'symm')
Gy = convolve2d(gray , Hy , mode ='same' , boundary = 'symm')

G = np.sqrt(Gx**2 + Gy**2)
plt.figure(figsize=(6 , 6))
plt.imshow(G , cmap = 'gray')
plt.axis('off')
plt.show()