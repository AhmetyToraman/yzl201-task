import matplotlib

matplotlib.use("TkAgg")

import matplotlib.pyplot as plt

def plot(dataset,alpha,beta,prediction,day):
    '''
    :param dataset: The dataset to plot the points of 
    :param alpha: fitted linear model constant
    :param beta: fitter linear model slope
    :param prediction: Prediction value for given day
    :param day: The day to predict the value of
    :type dataset: numpy array
    :type alpha: float
    :type beta: float
    :type prediction: float
    :type day: int
    :raise TypeError: If dataset is not a numpy array
    :raise TypeError: If alpha is not a float
    :raise numpy._core._exceptions._UFuncNoLoopError: If beta is not a float
    :raise ValueError: If prediction is not a float
    :raise TypeError: If day is not an integer
    :return: None
    :rtype: NaN
    '''
    x = dataset[:,0]
    y = dataset[:,1]
    x_line = [0, day]
    y_line = [alpha, alpha + beta*day]
    plt.plot(x_line,y_line)
    plt.plot(day,prediction,marker="o",linestyle="None")
    plt.plot(x,y, linestyle="None", marker =".")
   
    plt.xlabel("Day")
    plt.ylabel("USD")
    plt.title("Exchange Rate")
    plt.show()

    
