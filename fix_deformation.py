import pandas as pd
import numpy as np


def fix_deformation(dataframe):
    '''
    Clears the deformations and returnes the data as 2x2 numpy array
    :param dataframe: Dataframe to clean
    :type dataframe: pandas dataframe
    :raise AttributeError: If dataframe is not a pandas dataframe
    :return: Cleaned dataframe
    :rtype: numpy array
'''
    DEG = 45
    RAD = DEG * np.pi/180
    A = dataframe.to_numpy()
    
    A[:,1] *= 2
    A[:,1] -= 5
    x = A[:,0].copy()
    y = A[:,1].copy()
    A[:,0] = x*np.cos(RAD) - y*np.sin(RAD)
    A[:,1] = x*np.sin(RAD) + y*np.cos(RAD)
    A[:,0] *= 100
    A[:,0] += 1500
    A[:,0] = A[:,0].round()



    return A


    