# Choosing a Dataset

You will use one dataset from here to the end of the course. Every model in Unit 4 is fit once on the penguins or the cars and once on yours, and the final project is built on it.

## What it needs

`check_dataset.py` tests all of these. Run it before you commit to a file.

| Need | Why |
|---|---|
| A CSV file under 50 MB | It goes into your repository |
| At least 200 rows | A model needs rows to learn from and rows to be tested on |
| One target column, the thing to predict | A number (price, score, time) or a category with 2 to 10 values (win or loss, species, genre) |
| At least 3 number columns besides the target | The model learns from these |
| A target that is filled in for at least 95 percent of the rows | A blank target cannot be learned from |
| For a category target, at least 20 rows of each value | Three examples of a class is not enough |

## What it may not be

- Data about you, your classmates, or anyone at school.
- Data you are not allowed to share. Public data only.
- The penguins or the cars.

## Where to look

| Interest | Where | What to know |
|---|---|---|
| Sports | FiveThirtyEight's data on GitHub (`fivethirtyeight/data`) and Sports Reference sites | FiveThirtyEight's folders each hold a CSV and a README. Sports Reference tables have a "Get table as CSV" option under Share & Export |
| Music, film, games | Kaggle Datasets (`kaggle.com/datasets`) | A free account is needed to download. Check the license line on the dataset page |
| Science and health | UCI Machine Learning Repository (`archive.ics.uci.edu`) | Built for machine learning practice. Each dataset page names its target |
| Cities, weather, government | `data.gov` and city open data sites | Large files. Filter before you download |
| The world over time | Our World in Data on GitHub (`owid/owid-datasets`) | One row per country per year |
| A bit of everything | TidyTuesday on GitHub (`rfordatascience/tidytuesday`) | A new dataset every week since 2018, each with a description of its columns |
| Starter sets | seaborn-data on GitHub (`mwaskom/seaborn-data`) | Small and clean: `diamonds.csv`, `titanic.csv`, `taxis.csv`, `tips.csv`. A fallback if nothing else passes |

## How to get a CSV off GitHub

Open the file on GitHub, click **Raw**, and save the page into your `data/` folder with a `.csv` name.

## If the checker fails

| FAIL line | What to try |
|---|---|
| rows | Find a bigger file, or a file with one row per game or per item and not one row per season or per group |
| number columns | Pick a dataset with more measurements |
| classes | Choose a different target, or a number target |
| smallest class | Drop the rare values in Ex 45, or choose a different target |
| blank | Choose a different target |
