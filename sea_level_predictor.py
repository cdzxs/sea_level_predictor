import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')
    
    # Create scatter plot
    fig, ax = plt.subplots()
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Create first line of best fit
    res = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    x_vals = range(df['Year'].min(), 2051)
    y_vals = res.intercept + res.slope * x_vals
    ax.plot(x_vals, y_vals, 'r')

    # Create second line of best fit
    recent_df = df[df['Year'] >= 2000]
    recent_res = linregress(recent_df['Year'], recent_df['CSIRO Adjusted Sea Level'])
    recent_x_vals = range(2000, 2051)
    recent_y_vals = recent_res.intercept + recent_res.slope * recent_x_vals
    ax.plot(recent_x_vals, recent_y_vals, 'g')

    # Add labels and title
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()