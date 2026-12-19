import pandas as pd
import numpy as np
from scipy.stats import lognorm
import matplotlib.pyplot as plt

#input parameters (years to filter data)
start_year = 1920
end_year = 2023

aquifers = {
    'Ogallala': {
        'color': 'lightblue',
        'path': '/Users/finleydavis/Desktop/csvs final/Ogallala_Final.csv',
        'xlim': 800 * 0.3048
    },
    'Edwards (Balcones Fault Zone)': {
        'color': 'darkblue',
        'path': '/Users/finleydavis/Desktop/csvs final/Edwards (Balcones Fault Zone) Aquifer)_Final.csv',
        'xlim': 2000 * 0.3048
    },
    'Edwards-Trinity Plateau': {
        'color': 'lightgreen',
        'path': '/Users/finleydavis/Desktop/csvs final/Edwards-Trinity Plateau_Final.csv',
        'xlim': 1000 * 0.3048
    },
    'Carrizo-Wilcox': {
        'color': 'red',
        'path': '/Users/finleydavis/Desktop/csvs final/Carrizo-Wilcox_Final.csv',
        'xlim': 1500 * 0.3048
    },
    'Gulf Coast': {
        'color': 'yellow',
        'path': '/Users/finleydavis/Desktop/csvs final/Gulf Coast_Final.csv',
        'xlim': 1500 * 0.3048
    },
    'Pecos Valley': {
        'color': 'orange',
        'path': '/Users/finleydavis/Desktop/csvs final/Pecos Valley_Final.csv',
        'xlim': 1400 * 0.3048
    },
    'Seymour': {
        'color': 'brown',
        'path': '/Users/finleydavis/Desktop/csvs final/Seymour_Final.csv',
        'xlim': 200 * 0.3048
    },
    'Trinity': {
        'color': 'green',
        'path': '/Users/finleydavis/Desktop/csvs final/Trinty_Final.csv',
        'xlim': 1500 * 0.3048
    },
    'Hueco-Mesilla Bolsons': {
        'color': 'pink',
        'path': '/Users/finleydavis/Desktop/csvs final/Hueco-Mesilla Basin_Final.csv',
        'xlim': 1500 * 0.3048
    }
}

#create a csv file to store the stats
stats_df = pd.DataFrame(columns=['Aquifer', 'Estimated ln mu', 'Estimated ln sigma', 'Estimated mu', 'Interquartile Range Q1', 'Interquartile Range Q3', 'Interquartile Range IQR', 'Median Depth'])
stats_df.to_csv('/Users/finleydavis/Desktop/_log_normal_stats.csv', index=False)

print('Stats\n') 

for aquifer in aquifers:
    file_path = aquifers[aquifer]['path']

    #aquifer = 'Ogallala'  #specify the aquifer name here
    #load in file path
    #file_path = f'/Users/finleydavis/Desktop/Cardenas Research/Raw Data/Parsed Aquifers/Date Sorted/corrected/{aquifer}.csv'
    df = pd.read_csv(file_path)

    #rename columns based on csv file
    df.columns = ['Index', 'Lat', 'Long', 'County', 'Date', 'Depth']

    #convert date column to datetime object
    #this means these values are being converted to dates and can be manipulated as dates instead of text strings
    df['Date'] = pd.to_datetime(df['Date'], format='%Y', errors='coerce')

    #commenting out this below line since there are not any invalid dates
    #this would be used for an unflitered dataset
    #invalid_date_rows = df[df['Date'].isna()].index.tolist()

    #converting to list of valid dates
    valid_date_rows = df[df['Date'].notna()].index.tolist()

    #this is the code that would be used for an unfiltered dataset to see which rows have invalid dates
    """
    print(f"Rows with invalid dates: {len(invalid_date_rows)}")
    print(f"Location of rows with invalid dates: {invalid_date_rows}")
    print(f"Rows with valid dates: {len(valid_date_rows)}")
    print(f"Location of rows with valid dates: {valid_date_rows}")
    print(f"Rows with invalid depths: {df['Depth'].isna().sum()}")
    df = df.dropna(subset=['Date'])
    """

    #filtering the dataset to only include rows with valid dates listed above
    df = df[(df['Date'].dt.year >= start_year) & (df['Date'].dt.year <= end_year)]

    #convert depth column to numeric values
    #this means these values are being converted to numbers and can be manipulated as numbers instead of text strings, similar to above
    df['Depth'] = pd.to_numeric(df['Depth'], errors='coerce')
    #drop rows with NaN values in the depth column
    df = df.dropna(subset=['Depth'])


    #log normal distribution equation, just for notes
    #Log normal dist - X = e^(\mu + \sigma * Z) where Z is a standard normal variable
    #giving the data to the lognormal distsribution
    depth_data = df['Depth'].values * 0.3048  #convert to meters
    #this is converting the data to log space
    log_depth = np.log(depth_data)
    #mu is mean, sigma is standard deviation
    mu, sigma = log_depth.mean(), log_depth.std()

    #mu = np.exp(log_depth.mean() + 0.5 * log_depth.std() ** 2)
    print(f'{aquifer}\n')
    print(f'estimated ln mu: {np.exp(log_depth.mean() + 0.5 * log_depth.std() ** 2)}')
    print(f'estimated ln sigma: {log_depth.std()}')
    print(f'estimated mu: {np.exp(mu)}')
    #interquartile range (IQR) is the range between the 25th and 75th percentiles of the data
    Q1 = np.percentile(depth_data, 25)
    Q3 = np.percentile(depth_data, 75)
    median = np.median(depth_data)
    IQR = Q3 - Q1
    print(f'Interquartile Range: Q1 - {Q1}, Q3 - {Q3}, IQR - {IQR}')
    print(f'Median Depth: {median}')

    #print data to csv
    stats_df = pd.DataFrame({
        'Aquifer': [aquifer],
        'Estimated ln mu': [np.exp(log_depth.mean() + 0.5 * log_depth.std() ** 2)],
        'Estimated ln sigma': [log_depth.std()],
        'Estimated mu': [np.exp(mu)],
        'Interquartile Range Q1': [Q1],
        'Interquartile Range Q3': [Q3],
        'Interquartile Range IQR': [IQR],
        'Median Depth': [np.median(depth_data)]
    })
    #add stats to one csv
    #stats_df.to_csv('/Users/finleydavis/Desktop/_log_normal_stats.csv', mode='a', header=not pd.read_csv('/Users/finleydavis/Desktop/_log_normal_stats.csv').empty, index=False)


    #giving the x variable to the lognormal distribution
    xlim = aquifers[aquifer]['xlim']
    depth_data_clipped = depth_data[depth_data <= xlim]  # clip outliers before binning
    x = np.linspace(0, xlim, 100)
    #this is the lognormal distribution function
    pdf = lognorm.pdf(x, s=sigma, scale=np.exp(mu))

    """
    Line 1: Creating the x variable
    Purpose: This line generates an array of 100 evenly spaced values between the minimum and maximum values of depth_data.
    Components:
    np.linspace(start, stop, num): A NumPy function that returns num evenly spaced samples, calculated over the interval [start, stop].
    min(depth_data): Finds the minimum value in the depth_data array.
    max(depth_data): Finds the maximum value in the depth_data array.
    100: Specifies the number of samples to generate.
    Line 2: Calculating the Lognormal Distribution PDF
    Purpose: This line calculates the probability density function (PDF) of the lognormal distribution for the values in x.
    Components:
    lognorm.pdf(x, s, scale): A SciPy function that computes the PDF of the lognormal distribution at each value in x.
    x: The array of values where the PDF is evaluated.
    s=sigma: The shape parameter (standard deviation of the underlying normal distribution).
    scale=np.exp(mu): The scale parameter, which is the exponential of the mean (mu) of the underlying normal distribution.
    Summary
    The first line generates a range of values (x) based on the data in depth_data.
    The second line calculates the lognormal distribution's PDF for these values using specified parameters (sigma and mu).
    This setup is typically used to visualize or analyze the distribution of data that follows a lognormal distribution.
    """

    #plotting the data
    plt.figure(figsize=(10, 6))
    #depth_data is listed above, alpha is the transparency of the data, color is the color of the data, edgecolor is the color of the edges of the data
    #bins refers to number of divisions used to group the histogram data
    #density is the density of the data
    #alpha - the frequency of the data in each bin is plotted
    bins = np.linspace(0, xlim, 21)  # 21 edges = 20 bins
    plt.hist(depth_data_clipped, bins=bins, density=True, alpha=0.6, color='b', edgecolor='black', label=True)    #x is the x variable r is the color of the line


    #linewidth is the width of the line
    #adding a vertical line for the mean of the depth data
    #plt.axvline(x=np.exp(mu), color='g', linestyle='--', linewidth=2, label='Mean Depth') #geometric mean of the data, accounts for skewed data
    #plt.axhline(x=np.exp(mu), color='g', linestyle='--', linewidth=2, label='Mean Depth') #this is for horizontal setting

    #adding text box with mu and sigma values
    props = dict(boxstyle='round', facecolor='wheat', alpha=0.5)
    #plt.text(0.95, 0.95, textstr, transform=plt.gca().transAxes, fontsize=12,
    #         verticalalignment='top', horizontalalignment='right', bbox=props)
    #plotting the lognormal distribution function
    #switch x and pdf for horizontal plot
    plt.xlim(0, xlim)

    plt.plot(x, pdf, 'r', linewidth=2) #peak is most likely value, most common well depth    #labels
    plt.gca().set_facecolor('lightgrey') 
    plt.gca().patch.set_alpha(0.2)

    plt.title(f'{aquifer} Lognormal Distribution of Well Depth Data ({start_year}-{end_year})')
    plt.xlabel('Depth')
    plt.ylabel('Density')
    plt.legend(['Histogram','Fitted PDF'])
    #plt.show()
    plt.savefig(f'/Users/finleydavis/Desktop/aq/pdf/ln dist/{aquifer}_lognormal_distribution.pdf', dpi=300)
