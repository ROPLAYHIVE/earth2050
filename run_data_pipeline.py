
from modules.data_loader import load_datasets

from modules.data_inspection import (
    inspect_datasets,
    save_inspection_report
)

from modules.preprocessing import (
    preprocess_all,
    save_processed_datasets
)

import traceback

def main():

    print("\nEARTH 2050 DATA PIPELINE STARTED", flush=True)

    try:

        print("\n[1] Loading datasets...", flush=True)

        datasets = load_datasets()

        print("[SUCCESS] All datasets loaded!", flush=True)

        print("\n[2] Inspecting datasets...", flush=True)

        inspect_datasets(datasets)

        print("[SUCCESS] Inspection completed!", flush=True)

        print("\n[3] Saving inspection report...", flush=True)

        save_inspection_report(datasets)

        print("[SUCCESS] Report saved!", flush=True)

        print("\n[4] Preprocessing datasets...", flush=True)

        processed = preprocess_all(datasets)

        print("[SUCCESS] Preprocessing completed!", flush=True)

        print("\n[5] Saving processed datasets...", flush=True)

        save_processed_datasets(processed)

        print("[SUCCESS] All processed datasets saved!", flush=True)

        print("\nFINAL DATASET SUMMARY")

        for name, df in processed.items():

            print(
                name,
                "->",
                df.shape,
                flush=True
            )

        print("\nPIPELINE COMPLETED SUCCESSFULLY!")

    except Exception:

        print("\nERROR OCCURRED:", flush=True)

        traceback.print_exc()


if __name__ == "__main__":
    main()
