# MA719_Assignment_Project
A small Project of a data analysis to answer one question about a penguin dataset. 
We are using Python and pandas which includes my own functions and pytest tests 

# Choosing the question & data for the problems
# Questions:-  
1)Do male penguins weigh more than female penguins, and by how much?
## We have choosen this first question for the project

2)Which of the three species has the most variable body mass?

3)Do penguins on one island differ from those on another --- and is that really an island effect?


# Data:-
I am using CSV File provided in labs as penguins.csv. I will be using the same file for this project.
It has data of penguins with 140 rows & 7 columns .
It contains 7 columns as listed below :-.
1. species
2. island
3. bill_length_mm
4. flip_length_mm
5. body_mass_g
6. sex
7. year

# Files :-
1. Penguin_analysis.ipynb --> Loading & checking the data using this file. Fetch some required data & display the results in the bar chart.
2. penguin_functions.py--> Contains the functions each with a docstrings explaining what the function does & used in the notebook.
3. penguin_data_testing.py--> Contains the test in which we use the funtions & verifying the tests present in the file.
4. penguins.csv--> File with the data of penguins. 
5. README.md-->It is the readmefile with all information what we have done in this project.


# Main Finding:-
Male penguins are heavier than female penguins and we found out that mass_difference is 682.244 grams.

# How to run
1. Keep all files in the same folder and open `Penguin_analysis.ipynb` in Jupyter.
2. Choose Run → Restart Kernel and Run All Cells.
3. Run the tests with `pytest` (the last notebook cell does this).




