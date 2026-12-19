# Dataset creation and evaluation

This project's goal was to create one custom dataset, and to audit one existing dataset.  My chosen topic of interest was audio dramas, with a focus on genre trends.  

For additional exploration into the findings from this, head on over to [the data essay portion](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a1/blob/main/final-project/jack/data-essay.md)!  


## Files

`data-essay.md`: A data essay explaining my process, findings, and limitations, among other things.

`requirements.txt`: Required libraries for all scripts.

`custom-dataset-script.py`: A Python script that allows the user to input data, and receive a structured `.json` file.

`custom-dataset.json`: The custom dataset that I created using the above script.

`custom-dataset-charts.ipynb`: A Jupyter Notebook that creates a series of charts based on the custom dataset.

`existing-dataset-script.py`: A Python script that allows the user to input data, and receive a structured `.json` file.

`existing-dataset.json`: The dataset that I cleaned and transformed using the above script.

`existing-dataset-charts.ipynb`: A Jupyter Notebook that creates a series of charts based on the existing dataset.


## How to use

Download the project files, and open the project folder in the terminal.  To install all required libraries, run:

```
pip install -r requirements.txt
```

-----

#### To use the Custom Dataset script:

In the terminal, run:

```
python3 custom-dataset-script.py
```

This will automatically start the script.  It will prompt you to add data about a single audio drama across a number of fields, including Title, Creator, and Release Year.  Once the new data is confirmed, it will automatically add this to `custom-dataset.json`.  

>Note: In order for the script to function, you must have a file named `custom-dataset.json` in the project folder with at least one structured audio drama.  

-----

#### To use the Existing Dataset script:

In the terminal, run:

```
python3 existing-dataset-script.py
```

This will automatically start the script.  It will prompt you to add data about a single audio drama across a number of fields, including Title, Creator, and Genre.  Once the new data is confirmed, it will automatically add this to `existing-dataset.json`.  

>Note: In order for the script to function, you must have a file named `existing-dataset.json` in the project folder with at least one structured audio drama.  

>Note2: This script was developed specifically for reformatting [this existing dataset](https://www.reddit.com/r/podcasts/comments/aknnta/looking_for_a_new_audio_drama_heres_a_list_of_100/).  Your mileage may vary if adapting this script to other datasets.  

-----

#### To load either dataset's Jupyter Notebook:

In the terminal, run: 

```
jupyter notebook
```

This will automatically open the Jupyter Notebook in a browser tab.  Select your desired `.ipynb` file.  If any of the data does not show up, navigate to the `Run` in the menu bar, and select `Run All Cells`.  

When you are finished, type `Ctrl + C` in the terminal to shut down your Jupyter Notebook session.  


## AI use

No AI was used in this project.


