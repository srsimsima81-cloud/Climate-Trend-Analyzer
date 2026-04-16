import matplotlib.pyplot as plt

def plot_all(df):

    plt.figure()
    plt.plot(df["date"], df["temperature"])
    plt.title("Temperature Trend")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("images/temp_trend.png")   
    plt.close()

    plt.figure()
    plt.plot(df["date"], df["rainfall"])
    plt.title("Rainfall Trend")
    plt.tight_layout()
    plt.savefig("images/rainfall_trend.png")  
    plt.close()