import os
import glob
import pandas as pd

from quality_assessment import quality_gate


def run_batch_tests(dataset_dir="test_dataset"):

    records = []

    image_paths = glob.glob(f"{dataset_dir}/*/*.*")

    for path in image_paths:

        folder = os.path.basename(os.path.dirname(path))
        filename = os.path.basename(path)

        result = quality_gate(path)

        records.append({

            "File": filename,

            "Expected Category": folder,

            "Passed": result["passed"],

            "Composite Score": result["composite_score"],

            "Blur Score": result["blur"]["blur_score"],

            "Brightness": result["brightness"]["brightness"],

            "Glare Fraction": result["glare"]["glare_fraction"],

            "ROI Fraction": result["roi"]["roi_fraction"],

            "Ridge Score": result["ridge"]["ridge_score"],

            "Guidance": result["guidance"]

        })

    df = pd.DataFrame(records)

    print("\n")
    print("=" * 80)
    print("FINGERPRINT QUALITY CONTROL REPORT")
    print("=" * 80)
    print(df)

    df.to_csv("test_results.csv", index=False)
    

    print("\nResults saved to test_results.csv")
    
    print(df[[
    "File",
    "Expected Category",
    "Blur Score",
    "Passed"
    ]])


if __name__ == "__main__":

    run_batch_tests()