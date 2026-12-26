# Basketball-metrics-prediction-with-linear-regression
Chicago Bulls metrics prediction based on open data with the help of linear regression.

To test the code, I created the lists test_data and stats_data, where test_data contains the x-axis values (sample data). stats_data contains the y-axis values predicted by the linear regression. 

**Metrics definition:**
- 2P - 2-Point Field Goals
- 3P - 3-Point Field Goals
- W - wins per season
- L - losses per season
- SRS - is a club rating, which is calculated as average point difference + strength of the other rivals

## Prediction for 2P based on 3P
The data for 3P (test_data) and 2P (stats_data):\
<img width="467" height="348" alt="image" src="https://github.com/user-attachments/assets/e34a0c07-f55d-40fa-b30e-06485e1225e4" />

Prediction for 2P based on 3P:\
<img width="640" height="480" alt="Figure_1" src="https://github.com/user-attachments/assets/b9f6fece-e2ea-4910-8ac7-cb4992465857" />
<img width="533" height="613" alt="Figure_2" src="https://github.com/user-attachments/assets/5112fbd5-8857-429c-8d7f-0b03773f21fe" />

## Prediction for 3P based on 2P
The data for 2-Point Field Goals (test_data) and 3-Point Field Goals (stats_data):\
<img width="468" height="352" alt="image" src="https://github.com/user-attachments/assets/824c3c6c-ecc4-4958-b836-555e75858a35" />

Prediction for 3P based on 2P:\
<img width="640" height="480" alt="Figure_1" src="https://github.com/user-attachments/assets/440c6a1b-4311-4585-8308-3ca6ae3575bd" />
<img width="533" height="613" alt="Figure_2" src="https://github.com/user-attachments/assets/963dad1d-03fa-4924-b918-37623439659d" />

## Prediction W based on SRS
The data for SRS (test_data) and W (stats_data):\
<img width="470" height="348" alt="image" src="https://github.com/user-attachments/assets/129d6ff1-d7fc-4988-8540-33515794f602" />

Prediction for W based on SRS:\
<img width="640" height="480" alt="Figure_1" src="https://github.com/user-attachments/assets/326a34a3-b4ab-492b-8ce1-8372503d30bc" />
<img width="631" height="603" alt="Figure_2" src="https://github.com/user-attachments/assets/e1fd9e41-0ec9-41fa-951b-f4ed1e52415d" />

## Prediction L based on SRS
The data for SRS (test_data) and L (stats_data):\
<img width="466" height="349" alt="image" src="https://github.com/user-attachments/assets/63508383-09eb-42a9-bc99-b4f41b9b9a24" />

Prediction for W based on SRS:\
<img width="640" height="480" alt="Figure_1" src="https://github.com/user-attachments/assets/6c31dc99-c463-4c31-836c-e65e4cbe11a4" />
<img width="604" height="564" alt="Figure_2" src="https://github.com/user-attachments/assets/d59573ff-82a7-4add-a9e5-42572700d11c" />

The dataset was created using the data from:
- https://www.basketball-reference.com/teams/CHI/
- https://www.basketball-reference.com/teams/CHI/stats_basic_totals.html 
