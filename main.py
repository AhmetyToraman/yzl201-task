from read_and_filter import read_and_filter
from fix_deformation import fix_deformation
from fit_and_predict import fit_and_predict
from plot import plot

DAY = 2500


def main():
    filtered_df = read_and_filter("data.csv",55)
    cleaned_matrix = fix_deformation(filtered_df)
    alpha, beta, prediction = fit_and_predict(cleaned_matrix,DAY)


    plot(cleaned_matrix, alpha, beta, prediction, DAY)

















if __name__ == "__main__":
    main()    