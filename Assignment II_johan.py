import pandas as pd 

class DataProcessor:
    def __init__(self, file_path):
        self.file_path = file_path
        self.data = None

    def read_dataset(self):
        try:
            self.data = pd.read_csv(self.file_path)
            print(f"Dataset succesfully read from {self.file_path}")

        except Exception as e:
            print(f"An error ocurred while reading the dataset: {e}")

    def save_dataset(self, save_path):
        try:
            self.data.to_csv(save_path, index = False)
            print(f"Dataset succesfully saved to {save_path}")
        except Exception as e:
            print(f"An error occurred while saving the dataset: {e}")

    def clean_data(self):
        self.data['Gender'] = self.data['Gender'].astype(str)
        self.data['Occupation'] = self.data['Occupation'].astype(str)
        self.data[['Gender', 'Occupation']] = self.data[['Gender', 'Occupation']].fillna("N/A")
        print("Missing values replaced with 'N/A'.")
        
        self.data['Gender'] = self.data['Gender'].replace({
            'F': 'Female', 'f': 'Female',
            'M': 'Male', 'm': 'Male' 
        })
        print("Gender values standardized to 'Male' and 'Female'.")

        avg_age_male = self.data[self.data['Gender'] == 'Male']['Age'].mean()
        avg_age_female = self.data[self.data['Gender'] == 'Female']['Age'].mean()

        self.data.loc[(self.data['Age'].isna()) & (self.data['Gender'] == 'Male'), 'Age'] = avg_age_male
        self.data.loc[(self.data['Age'].isna()) & (self.data['Gender'] == 'Female'), 'Age'] = avg_age_female
        print(f"Missing age values filled based on gender-specific averages: Male = {avg_age_male:.2f}, Female = {avg_age_female:.2f}")

    def transform_data(self):
        self.data['Age'] = pd.to_numeric(self.data['Age'], errors = 'coerce')

        avg_age_male = self.data[self.data['Gender'] == 'Male']['Age'].mean()
        avg_age_female = self.data[self.data['Gender'] == 'Female']['Age'].mean()
        print(f"Average age calculate: Male = {avg_age_male}, Female = {avg_age_female}")

        self.data.loc[(self.data['Age'].isna()) & (self.data['Gender'] == 'Male'), 'Age'] = avg_age_male
        self.data.loc[(self.data['Age'].isna()) & (self.data['Gender'] == 'Female'), 'Age'] = avg_age_female
        print("Missing age values filled based on genders specific averages.")

class StatisticalAnalyzer(DataProcessor):
    def __init__(self, file_path):
        super().__init__(file_path)

    def calculate_overall_average_age(self):
        return self.data['Age'].mean()
    
    def calculate_gender_specific_averages(self):
        avg_age_male = self.data[self.data['Gender'] == 'Male']['Age'].mean()
        avg_age_female = self.data[self.data['Gender'] == 'Female']['Age'].mean()
        return avg_age_male, avg_age_female
    
    def calculate_age_ranges(self):
        male_age_range = (self.data[self.data['Gender'] == 'Male']['Age'].min(),
                          self.data[self.data['Gender'] == 'Male']['Age'].max())
        femmale_age_range = (self.data[self.data['Gender'] == 'Female']['Age'].min(),
                          self.data[self.data['Gender'] == 'Female']['Age'].max())
        return male_age_range, femmale_age_range
    
    def generate_gender_distribution_report(self):
        gender_distribution = self.data['Gender'].value_counts()
        return gender_distribution
    
    def analyze_data(self):
        overall_avg_age = self.calculate_overall_average_age()
        avg_age_male, avg_age_female = self.calculate_gender_specific_averages()
        male_age_range, female_age_range = self.calculate_age_ranges()
        gender_distribution = self.generate_gender_distribution_report()

        print("Analysis Report:")
        print(f"Overale Average Age: {overall_avg_age}")
        print(f"Average Age - Male: {avg_age_male}, Female: {avg_age_female}")
        print(f"Age Range - Male: {male_age_range}, Female: {female_age_range}")
        print("Gender Distribution")
        print(gender_distribution)

    def get_top_n_oldest_and_youngest(self, N=5):
        top_n_youngest = self.data.nsmallest(N, 'Age')
        top_n_oldest = self.data.nlargest(N, 'Age')
        return top_n_oldest, top_n_youngest

    def count_individuals_in_age_ranges(self, ranges):
        counts = {}
        for age_range in ranges:
            lower, upper = age_range
            counts[f'{lower}-{upper}'] = self.data[(self.data['Age'] >= lower) & (self.data['Age'] <= upper)].shape[0]
        return counts

    def group_by_attribute(self, attribute):
        grouped_data = self.data.groupby(attribute)['Age'].mean()
        return grouped_data

    def advanced_analysis(self, N=5):
        top_n_oldest, top_n_youngest = self.get_top_n_oldest_and_youngest(N)
        age_range = [(0,18), (19,35),(36,60),(61,100)]
        age_range_counts = self.count_individuals_in_age_ranges(age_range)
        occupation_grouping = self.group_by_attribute('Occupation')


        print("\nAdvance Analysis Report:")
        print(f"\nTop {N} Youngest Individuals:")
        print(top_n_youngest)
        print(f"\nTop {N} Oldest individuals:")
        print(top_n_oldest)
        print(f"\nCount of Individuals in Age Range:")
        for age_range, count in age_range_counts.items():
            print(f"{age_range}: {count}")
        print("\nAverage Age by Occupation:")
        print(occupation_grouping)

def main(file_path):
    analyzer = StatisticalAnalyzer(file_path)
    analyzer.read_dataset()
    save_path = "output_dataset.csv"
    analyzer.save_dataset(save_path)
    analyzer.clean_data()
    analyzer.transform_data()

    analyzer.analyze_data()
    analyzer.advanced_analysis(N=5)

if __name__ == "__main__":
    file_path = r"C:/Users/felip/Documents/DSMM_Introduction_to_Programming_1123/Assignment_2/sample dataset .csv"
    main(file_path)