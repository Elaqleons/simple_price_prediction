# House Price Estimator

A small web interface for estimating a house price with a trained scikit-learn linear regression model. The app uses the saved model and scaler in `project/` without changing or retraining them.

## Project files

- `app.py` — serves the web page and prediction endpoint using Python's built-in HTTP server.
- `index.html` — responsive property form and estimate display.
- `project/house_price_model.pkl` — trained regression model.
- `project/house_price_scaler.pkl` — feature scaler used when training the model.
- `project/price_regre.csv` — dataset used by the training notebook.
- `project/regression.ipynb` — model training and evaluation notebook.

## Requirements

- Python 3.10 or newer
- `joblib`, `pandas`, and `scikit-learn`

Install the Python packages if they are not already installed:

```bash
python -m pip install joblib pandas scikit-learn
```

## Run locally

From the project root, run:

```bash
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser. Stop the server with `Ctrl+C`.

## Property details

The estimator accepts these eight inputs:

| Field | Description | Unit or range |
| --- | --- | --- |
| `area_sqft` | Living area | Square feet |
| `bedrooms` | Number of bedrooms | Count |
| `bathrooms` | Number of bathrooms | Count |
| `floors` | Number of floors | Count |
| `house_age_years` | Age of the property | Years |
| `parking_spaces` | Available parking spaces | Count |
| `distance_to_city_km` | Distance to city center | Kilometers |
| `condition_rating_1_to_5` | Property condition | 1 to 5 |

The estimate is returned in USD. It is a model output for informational purposes and is not a formal appraisal.

## Prediction endpoint

The interface sends a JSON `POST` request to `/predict`. Example request:

```json
{
  "area_sqft": 1850,
  "bedrooms": 3,
  "bathrooms": 2,
  "floors": 2,
  "house_age_years": 12,
  "parking_spaces": 1,
  "distance_to_city_km": 8.5,
  "condition_rating_1_to_5": 4
}
```

Successful response:

```json
{
  "estimated_price": 250000.0
}
```

The numeric estimate above is an example of the response format, not a guaranteed prediction for those inputs.
