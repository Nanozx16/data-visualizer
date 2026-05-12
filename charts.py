import matplotlib.pyplot as plt

def bar_chart(df, x, y):
    df.plot(kind='bar', x=x, y=y)
    plt.tight_layout()
    plt.show()
