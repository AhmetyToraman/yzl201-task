import pandas as pd
import numpy as np

def fit_and_predict(dataset,day):
    '''
    Fits a line for data and predicts the USD value for given day
    :param dataset: Given dataset for TL and USD
    :param day: The day that the prediction made for
    :type dataset: numpy array
    :type day: int
    :raise AttributeError: If dataset is not a numpy array
    :raise TypeError: If day is not in integer
    :return: A tuple that consist coefficients of fitted line and prediction value
    :rtype: tuple
    '''
    x_count, _ = dataset.shape
    x_sum = dataset[:,0].sum()
    x_avg = x_sum/x_count
    y_sum = dataset[:,1].sum()
    y_avg = y_sum/x_count
    

    nominator = 0
    denominator = 0
    for i in range(x_count): 
        nominator += (dataset[i,0] - x_avg) * (dataset[i,1]- y_avg)
        denominator += (dataset[i,0] - x_avg)**2
    beta = nominator/denominator
    alpha = y_avg - beta*x_avg
    predicted = alpha + beta*day
    return alpha, beta, predicted



    


