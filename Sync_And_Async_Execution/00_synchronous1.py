import time

def fetch_data():
    print("fetching data....")
    time.sleep(2)

    data = [10,30,35,60,55]
    print("Data fetch successfullyy....")

    return data


def preprocess(data):

    print("Data is processing...")
    time.sleep(1)

    processed_data = [ x / 100 for x in data]

    print("Processing completed.")
    return  processed_data


def predict(data):
    print("Running model prediction...")
    time.sleep(2)

    predictions = [1 if x > 0.3 else 0 for x in data]
    print("Prediction completed!")

    return predictions



def main():
    data = fetch_data()
    processed_data = preprocess(data)
    predictions = predict(processed_data)

    print("Final Predictions: ",predictions)


main()