import numpy as np
import matplotlib.pyplot as plt
# Function that returns fitted model parameters to the dataset at datapath for each choice in degrees.
# 

def main(datapath, degrees):
    
    # Input
    # --------------------
    # datapath : A string specifying a .txt file 
    # degrees : A list of positive integers.
    #    
    # Output
    # --------------------
    # paramFits : a list with the same length as degrees, where paramFits[i] is the list of
    #             coefficients when fitting a polynomial of d = degrees[i].
    
    paramFits = []

    with open(datapath, 'r') as file:
        data = file.readlines()

    x = []
    y = []

    for line in data:
        i, j = line.split()
        x.append(float(i))
        y.append(float(j))
        
    for d in degrees:
        X = feature_matrix(x, d)
        beta = least_squares(X,y)
        paramFits.append(beta)
    # iterate through each n in the list degrees, calling the feature_matrix and least_squares functions to solve
    # for the model parameters in each case. Append the result to paramFits each time.
    '''
    fill in your code here
    '''

    return paramFits


# Function that returns the feature matrix for fitting a polynomial of degree d based on the explanatory variable
# samples in x.
#

def feature_matrix(x, d):
    
    # Input
    # --------------------
    # x: A list of the independent variable samples
    # d: An integer
    #
    # Output
    # --------------------
    # X : A list of features for each sample, where X[i][j] corresponds to the jth coefficient
    #     for the ith sample. Viewed as a matrix, X should have dimension (samples, d+1).

    # There are several ways to write this function. The most efficient would be a nested list comprehension
    # which for each sample in x calculates x^d, x^(d-1), ..., x^0.
    # Please be aware of which matrix colum corresponds to which degree polynomial when completing the writeup.
    '''
    fill in your code here
    '''
    x = np.array(x, dtype=float)
    n = len(x)
    X = np.zeros((n,d + 1))
    for i in range(d + 1):
        X[:, i] = x ** (d - i)
    return X


# Function that returns the least squares solution based on the feature matrix X and corresponding target variable samples in y.
def least_squares(X, y):
    # Input
    # --------------------
    # X : A list of features for each sample
    # y : a list of target variable samples.
    #
    # Outut
    # --------------------
    # B : a list of the fitted model parameters based on the least squares solution.
    
    X = np.array(X)
    y = np.array(y)
    B = np.linalg.inv(X.T @ X) @ X.T @ y
    # Use the matrix algebra functions in numpy to solve the least squares equations. This can be done in just one line.
    '''
    fill in your code here
    '''

    return B


if __name__ == "__main__":
    datapath = "poly.txt"

    file = open(datapath, 'r')
    data = file.readlines()
    x = []
    y = []
    for line in data:
        [i, j] = line.split()
        x.append(float(i))
        y.append(float(j))

    degrees = [1,2,3,4,5,6]
    paramFits = main(datapath, degrees)

    for idx in range(len(degrees)):
        print ("y_hat(x_"+str(degrees[idx])+")")
        print(paramFits[idx])
        print("****************")
    ### Part 1 ###
    # TODO: Complete 'main, 'feature_matrix', and 'least_squares' functions above

    ### Part 2 ###
    # The paramater values for degrees 2 and 4 have been provided as test cases in the README.
    # The output should match up to at least 3 decimal places rounded 
    
    
    
    # Write out the resulting estimated functions for each d.
    degrees = [2, 4] # TODO: Update the degrees,d to include 1, 3, 5 and 6. i.e. [1,2,3,4,5,6] and
    paramFits = main(datapath, degrees)
    for idx in range(len(degrees)):
        print("y_hat(x_"+str(degrees[idx])+")")
        print(paramFits[idx])
        print("****************")

  

    ### Part 3 ###
    # TODO: Visualize the dataset and these fitted models on a single graph
    # Use the 'scatter' and 'plot' functions in the `matplotlib.pyplot` module.

    # Draw a scatter plot
    plt.scatter(x, y, color='black', label='data')
    x_sort = np.linspace(min(x), max(x), 100)

    for i in range(len(degrees)):
        d = degrees[i]
        beta = paramFits[i]
        X_plot = feature_matrix(x_sort, d)
        y_hat = X_plot @ beta
        plt.plot(x_sort, y_hat, label=f'd={d}')

    plt.xlabel('x', fontsize=16)
    plt.ylabel('y', fontsize=16)
    plt.legend(fontsize=10, loc='upper left')
    plt.title('Polynomial Regression Fits')
    plt.show()

    best_degree = 4
    best_beta = paramFits[degrees.index(best_degree)]
    x_val = 2

    features_x2 = np.array([x_val**(best_degree - i) for i in range(best_degree + 1)])
    prediction = features_x2 @ best_beta
    print(f"Predicted value at x=2 (d={best_degree}): {prediction}")