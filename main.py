import os
import sys
import numpy as np
import tensorflow as tf
# Force eager execution to prevent "numpy() is only available..." errors
tf.config.run_functions_eagerly(True)

from src.data_manager import DataManager
from src.trainer import Trainer
from src.detector import Detector

def main():
    print("Welcome to Face Emotion Agent")
    data_manager = DataManager()
    
    # Check for existing data/model
    data, labels, label_map = data_manager.load_data()
    
    while True:
        choice = input("Do you want to train the agent? (y/n): ").strip().lower()
        if choice == 'y':
            data_path = input("Enter the absolute path to your data folder (should contain emotion subfolders): ").strip()
            
            print("Processing data... This might take a while.")
            new_data, new_labels, new_label_map = data_manager.load_and_process_user_data(data_path)
            
            if new_data is None or len(new_data) == 0:
                print("No data found or processed. Please check the path and images.")
                continue

            # Merge with existing data if possible, for now just overwrite or use new
            # Integrating new data logic
            data = new_data
            labels = new_labels
            label_map = new_label_map
            
            # Save processed data
            data_manager.save_data(data, labels, label_map)
            
            trainer = Trainer()
            print("Training started...")
            accuracy = trainer.train(data, labels, num_classes=len(label_map))
            print(f"Training finished. Accuracy: {accuracy*100:.2f}%")
            
        elif choice == 'n':
            break
        else:
            print("Invalid choice. Please enter 'y' or 'n'.")

    print("Starting Face Emotion Detection...")
    
    # Reload label map if not in memory (e.g. if we skipped training)
    if label_map is None:
         _, _, label_map = data_manager.load_data()

    if label_map is None:
        print("No label map found. The agent might predict numbers instead of emotion names.")

    detector = Detector(label_map=label_map)
    detector.start_detection()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"\nCRITICAL ERROR: {e}")
        input("Press Enter to exit...")
