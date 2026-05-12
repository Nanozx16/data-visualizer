from loader import load_csv
from charts import bar_chart
import sys

if __name__ == "__main__":
    df = load_csv(sys.argv[1])
    print(df.head())
