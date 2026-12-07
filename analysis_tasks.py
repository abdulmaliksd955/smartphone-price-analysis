"""Analysis tasks: an abstract base class and subclasses that each run a different analysis."""
from abc import ABC,abstractmethod
import pandas as pd

class AnalysisTask(ABC):
    """Base class which all subclasses must implement."""


    def __init__(self, title:str):
        self.title = title


    @abstractmethod
    def run(self, data):
        """All subclasses must implement method run to analyze data and return results."""

    def has_data(self, data : pd.DataFrame) -> bool:
        """Return True if data is a non-empty DataFrame; otherwise return False."""
        if not isinstance(data, pd.DataFrame) or data.empty:
            return False
        return True


    @property
    def title(self):
        return self._title
    
    @title.setter
    def title(self, title: str):
        if not isinstance(title,str) or len(title) < 2:
            raise ValueError("Title must be a string and the length should be more than 1.")
        self._title = title


class PriceSummary(AnalysisTask):


    def __init__(self, title: str, min_phones: int = 10):
        super().__init__(title)
        self.min_phones = min_phones


    @property
    def min_phones(self):
        return self._min_phones

    @min_phones.setter
    def min_phones(self, min: int):
        if not isinstance(min, int) or min < 1:
            raise ValueError("Minimum number of phones has to be positive!")
        self._min_phones = min


    def run(self, data: pd.DataFrame) -> dict:

        if not self.has_data(data):
            raise ValueError(f"{self.title}: no data to analyze.")
        # Price summary per brand, plus how much each brand charges per GB of RAM
        grouped_sorted_data : pd.DataFrame = ( data.groupby("Company Name")
                                                   .agg(count=("Launched Price (USA)", "count"),
                                                        mean=("Launched Price (USA)", "mean"),
                                                        median=("Launched Price (USA)", "median"),
                                                        median_per_gb_ram=("price_per_gb_ram", "median"))
                                                   .sort_values("mean",ascending = False)
                                                   .round(2)
                               )

        # check the minimum phones
        grouped_sorted_data = grouped_sorted_data[grouped_sorted_data["count"] >= self.min_phones] 

        if not self.has_data(grouped_sorted_data):                              
            raise ValueError(f"{self.title}: no brand has at least {self.min_phones} phones.")  

        # price range summary
        categorized : pd.Series=pd.cut(data["Launched Price (USA)"] , bins= [0,300,700,float("inf")], 
                                                            labels = ["Budget" , "Mid-Range", "Flagship"], right = False) # right = False means that every value on the boundry is considered to be in the corresponding label
                                                                                                       # e.g 300 is in mid-range , 700 is in flagship

        counts : pd.Series = categorized.value_counts().sort_index()

        percentage  : pd.Series = (counts / counts.sum() * 100).round(1) 

        price_range_summary : pd.DataFrame= pd.DataFrame({"count" : counts , "percent" : percentage}) 
       
        return {"by_brand":grouped_sorted_data , "by_price_range" : price_range_summary}   
    
                                            
class SpecificationComparison(AnalysisTask):
    """Compare USA launch prices across RAM levels and battery capacity groups."""

    def run(self, data: pd.DataFrame) -> dict:
        """Return price summaries by RAM level and by battery group."""
        if not self.has_data(data):
            raise ValueError(f"{self.title}: no data to analyze.")

        # clean_data() keeps phones with a missing battery value, so drop them here
        spec_data = data.dropna(subset=["Battery Capacity"])
        if not self.has_data(spec_data):
            raise ValueError(f"{self.title}: no phones with battery data.")

        # Price by RAM level (groupby already sorts RAM from small to large)
        price_by_ram = (
            spec_data.groupby("RAM")["Launched Price (USA)"]
            .agg(["count", "mean", "median"])
            .round(2)
        )

        # Price by battery group: first put each phone into a battery capacity group
        battery_groups = pd.cut(
            spec_data["Battery Capacity"],
            bins=[0, 4000, 5000, 6000, float("inf")],
            labels=["Under 4000", "4000-4999", "5000-5999", "6000+"],
            right=False,
        )
        price_by_battery = (
            spec_data.groupby(battery_groups, observed=False)["Launched Price (USA)"]
            .agg(["count", "mean", "median"])
            .round(2)
        )

        return {"by_ram": price_by_ram, "by_battery": price_by_battery}


def save_summary(results: dict, filename: str = "outputs/summary_results.csv") -> str:
    """Save every summary table in results to one CSV file and return its filename."""
    if not results:
        raise ValueError("No results to save.")

    # One entry per table, e.g. "Price by brand: by_brand" -> its DataFrame
    tables = {}
    for task_title, task_result in results.items():
        for table_name, table in task_result.items():
            tables[f"{task_title}: {table_name}"] = table

    # The dict keys become the "table" column; each table's index becomes the "group" column
    summary = pd.concat(tables, names=["table", "group"])
    summary.to_csv(filename)  # keep the index: it holds the table and group names
    print("Summary results saved to:", filename)
    return filename







