import pandas as pd
import matplotlib.pyplot as plt


class CSVData:

    def __init__(self, csv_path):
        self.csv_path = csv_path
        self.df = pd.read_csv(csv_path)

    def info(self):
        print(f"Loaded '{self.csv_path}' with {self.df.shape[0]} rows "
              f"and {self.df.shape[1]} columns.\n")


class HousingAnalyzer(CSVData):

    def __init__(self, csv_path):
        super().__init__(csv_path)

    def median_house_value(self):
        return self.df["median_house_value"].median()

    def replace_low_rooms(self, threshold=500):
        mask = self.df["total_rooms"] < threshold
        count = int(mask.sum())
        rooms_median = self.df["total_rooms"].median()
        self.df.loc[mask, "total_rooms"] = rooms_median
        return count, rooms_median

    def young_houses(self, max_age=25):
        return self.df[self.df["housing_median_age"] < max_age]


class HousingPlotter(HousingAnalyzer):

    def plot(self, x_col, y_col, filename="income_vs_house_value.png"):
        x_label = x_col.replace("_", " ").title()
        y_label = y_col.replace("_", " ").title()
        plt.figure(figsize=(8, 6))
        plt.scatter(self.df[x_col], self.df[y_col], alpha=0.6, color="teal")
        plt.title(f"{x_label} vs {y_label}")
        plt.xlabel(x_label)
        plt.ylabel(y_label)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(filename)
        plt.show()


def main():
    housing = HousingPlotter("data01.csv")
    housing.info()

    print("1) Median of median_house_value:", housing.median_house_value())

    count, rooms_median = housing.replace_low_rooms()
    print("Rows with total_rooms < 500:", count)
    print("   Replaced with median total_rooms:", rooms_median)

    young = housing.young_houses()
    print("housing_median_age values less than 25:")
    print(young["housing_median_age"].to_string())
    print("Full rows:")
    print(young.to_string())

    housing.plot("median_income", "median_house_value")


if __name__ == "__main__":
    main()