import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np
def draw_plot():
    # Read data from file
    df = pd.read_csv(r'/workspaces/boilerplate-sea-level-predictor/epa-sea-level.csv')

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(10,6))
    ax.scatter(x=df['Year'], 
               y=df['CSIRO Adjusted Sea Level'], 
               color='steelblue',
               alpha=0.6,
               s=25,
               edgecolors='none'
    )

    # Create first line of best fit
    res = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    res.slope
    res.intercept # y=mx+b
    years = np.arange(df['Year'].min(),2051,1)
    ax.plot(years, res.slope * years + res.intercept)

    # Create second line of best fit
    df = df.loc[df['Year'] >= 2000]
    years_=np.arange(2000, 2051, 1)
    res2 = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    res2.slope
    res2.intercept # y=mx+b
    ax.plot(years_, res2.slope * years_  + res2.intercept)
    
    # Add labels and title
    ax.set_title('Rise in Sea Level')
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()