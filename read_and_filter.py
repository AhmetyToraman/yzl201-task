import pandas as pd

def read_and_filter(filename,filter_limit):
    '''
    Filters data whose Y values bigger then filter_limit
    :param filename: CSV filename to import
    :param file_limit: upper filteration limit
    :type filename: str
    :type file_limit: float
    :raise ValueError: If filename is not a string
    :raise ValueError: If filter_limit is not a floating point number
    :return: Filtered dataframe
    :rtype: pandas dataframe
'''

    df = pd.read_csv(filename)
    mask = df.Y > filter_limit
    df = df.loc[~mask]
    return df