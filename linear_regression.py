import pandas as pd
import seaborn as sns
from scipy import stats
from matplotlib import pyplot as plt

# Test data
test_data_1 = [101, 235, 321, 466, 557, 622, 712, 845, 900, 1200]
test_data_2 = [2200, 2350, 2500, 2650, 2800, 2950, 3100, 3250, 3400, 3550]
test_data_3 = [-9.0, -6.5, -4.0, -2.0, 0.0, 2.0, 4.5, 7.0, 9.5, 11.5]
test_data_4 = [-8.5, -6.0, -3.5, -1.5, 0.5, 2.5, 5.0, 7.5, 9.0, 11.0]

# Statistical data
stats_data_1 = []
stats_data_2 = []
stats_data_3 = []
stats_data_4 = []

df = pd.read_csv("data.csv")
df_without_na = df.dropna(subset=["3P"])

print()
print(f"Removing rows with 'None' values:\n{df_without_na.head()}")

# Prediction for 2P based on 3P
angle_coefficient_1, intersection_point_1, pirson_correlation, result_valuebility, standard_error = stats.linregress(df_without_na["3P"], 
                                                                                                 df_without_na["2P"])

def first_linear_regression(x):
    line_equation = angle_coefficient_1 * x + intersection_point_1
    return line_equation


def first_plot():
    for i in test_data_1:
        prediction = first_linear_regression(i)
        stats_data_1.append(prediction)

    print()
    print(f"+=================================================+\n"
          f"|           Prediction for 2P based on 3P         |\n"
          f"+=================================================+\n"
          f"|        Test data       |        Stats data      |\n"
          f"+=================================================+")
    
    for i, j in zip(test_data_1, stats_data_1):
        i = round(i, 2)
        j = round(j, 2)

        print(f"|   {str(i).center(20)} |   {str(j).center(20)} |")

    print("+=================================================+")

    sns.set_theme(style="darkgrid")
    regplot = sns.regplot(x=df_without_na["3P"], y=df_without_na["2P"], line_kws={"color": "red"})
    regplot.set(title="2P based on 3P", xlabel="Test data (3P)", ylabel="Stats data (2P)")
        
    plt.show()
        
    relplot = sns.relplot(x=df_without_na["3P"], y=df_without_na["2P"], kind="scatter")
    relplot.set(title="2P based on 3P", xlabel="Test data (3P)", ylabel="Stats data (2P)")
            
    plt.show()

# Prediction for 3P based on 2P
angle_coefficient_2, intersection_point_2, pirson_correlation, result_valuebility, standard_error = stats.linregress(df_without_na["2P"], 
                                                                                                 df_without_na["3P"])

def second_linear_regression(x):
    line_equation = angle_coefficient_2 * x + intersection_point_2
    return line_equation


def second_plot():
    for i in test_data_2:
        prediction = second_linear_regression(i)
        stats_data_2.append(prediction)

    print()
    print(f"+=================================================+\n"
          f"|           Prediction for 3P based on 2P         |\n"
          f"+=================================================+\n"
          f"|        Test data       |        Stats data      |\n"
          f"+=================================================+")
        
    for i, j in zip(test_data_2, stats_data_2):
        i = round(i, 2)
        j = round(j, 2)

        print(f"|   {str(i).center(20)} |   {str(j).center(20)} |")

    print("+=================================================+")

    print()
    sns.set_theme(style="darkgrid")
    regplot = sns.regplot(x=df_without_na["2P"], y=df_without_na["3P"], line_kws={"color": "red"})
    regplot.set(title="3P based on 2P", xlabel="Test data (3P)", ylabel="Stats data (2P)")
    
    plt.show()
    
    relplot = sns.relplot(x=df_without_na["2P"], y=df_without_na["3P"], kind="scatter")
    relplot.set(title="3P based on 2P", xlabel="Test data (3P)", ylabel="Stats data (2P)")
        
    plt.show()


# Prediction for W based on SRS
angle_coefficient_3, intersection_point_3, pirson_correlation, result_valuebility, standard_error = stats.linregress(df["SRS"], df["W"])

def third_linear_regression(x):
    line_equation = angle_coefficient_3 * x + intersection_point_3
    return line_equation


def third_plot():
    for i in test_data_3:
        prediction = third_linear_regression(i)
        stats_data_3.append(prediction)

    print()
    print(f"+=================================================+\n"
          f"|           Prediction for W based on SRS         |\n"
          f"+=================================================+\n"
          f"|        Test data       |        Stats data      |\n"
          f"+=================================================+")
            
    for i, j in zip(test_data_3, stats_data_3):
        i = round(i, 2)
        j = round(j, 2)
        
        print(f"|   {str(i).center(20)} |   {str(j).center(20)} |")

    print("+=================================================+")

    print()
    regplot = sns.regplot(x=df["SRS"], y=df["W"], line_kws={"color": "red"})
    regplot.set(title="W based on SRS", xlabel="Test data (SRS)", ylabel="Stats data (W)")
    
    plt.show()
    
    relplot = sns.relplot(x=df["SRS"], y=df["W"], kind="scatter")
    relplot.set(title="W based on SRS", xlabel="Test data (SRS)", ylabel="Stats data (W)")
        
    plt.show()


# Prediction for L based on SRS
angle_coefficient_4, intersection_point_4, pirson_correlation, result_valuebility, standard_error = stats.linregress(df["SRS"], df["L"])

def fourth_linear_regression(x):
    line_equation = angle_coefficient_4 * x + intersection_point_4
    return line_equation


def fourth_plot():
    for i in test_data_4:
        prediction = fourth_linear_regression(i)
        stats_data_4.append(prediction)

    print()
    print(f"+=================================================+\n"
          f"|           Prediction for L based on SRS         |\n"
          f"+=================================================+\n"
          f"|        Test data       |        Stats data      |\n"
          f"+=================================================+")
            
    for i, j in zip(test_data_4, stats_data_4):
        i = round(i, 2)
        j = round(j, 2)

        print(f"|   {str(i).center(20)} |   {str(j).center(20)} |")

    print("+=================================================+")

    print()
    sns.set_theme(style="darkgrid")
    regplot = sns.regplot(x=df["SRS"], y=df["L"], line_kws={"color": "red"})
    regplot.set(title="L based on SRS", xlabel="Test data (SRS)", ylabel="Stats data (L)")

    plt.show()

    relplot = sns.relplot(x=df["SRS"], y=df["L"], kind="scatter")
    relplot.set(title="L based on SRS", xlabel="Test data (SRS)", ylabel="Stats data (L)")

    plt.show()


first_plot()
second_plot()
third_plot()
fourth_plot()
