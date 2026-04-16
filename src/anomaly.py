import matplotlib.pyplot as plt

def detect_anomalies(df):

    mean = df["temperature"].mean()
    std = df["temperature"].std()

    df["anomaly"] = abs(df["temperature"] - mean) > (2 * std)


    plt.figure()
    plt.plot(df["date"], df["temperature"], label="Temperature")
    plt.scatter(df[df["anomaly"]]["date"],
                df[df["anomaly"]]["temperature"],
                color="red", label="Anomaly")

    plt.legend()
    plt.title("Climate Anomalies")
    plt.tight_layout()
    plt.savefig("images/anomaly_plot.png")
    plt.close()

    return df