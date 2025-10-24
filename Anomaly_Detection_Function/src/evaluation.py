# src/evaluation.py

import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, auc, precision_recall_curve, confusion_matrix, ConfusionMatrixDisplay, classification_report
import pandas as pd

def evaluate_model(average_mse_normal, average_mse_abnormal, precision_target=0.94):
    num_samples = len(average_mse_abnormal)
    
    # Ensure that the normal sample array is large enough
    if len(average_mse_normal) >= num_samples:
        random_indices = np.random.choice(len(average_mse_normal), num_samples, replace=False)
        sampled_array = average_mse_normal[random_indices]
    else:
        raise ValueError("The array is smaller than the number of samples requested.")
    
    # Prepare true labels and scores
    y_true = np.concatenate([np.zeros(len(sampled_array)), np.ones(len(average_mse_abnormal))])
    y_scores = np.concatenate([sampled_array, average_mse_abnormal])

    # ROC and AUC
    fpr, tpr, thresholds = roc_curve(y_true, y_scores)
    roc_auc = auc(fpr, tpr)
    print()

    # Precision-Recall curve
    precision, recall, thresholds = precision_recall_curve(y_true, y_scores)
    f1_scores = 2 * (precision * recall) / (precision + recall)
    candidate_indices = np.where(precision >= precision_target)[0]
    best_idx = candidate_indices[np.argmax(f1_scores[candidate_indices])]
    best_threshold = thresholds[best_idx]

    # Predictions based on best threshold
    y_pred = np.where(y_scores > best_threshold, 1, 0)

    # Confusion matrix
    cm = confusion_matrix(y_true, y_pred)
    tn, fp, fn, tp = cm.ravel()

    # Normalized confusion matrix
    cm_normalized = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]  # Normalize by true labels

    # Display the normalized confusion matrix
    disp = ConfusionMatrixDisplay(confusion_matrix=cm_normalized, display_labels=['Normal', 'Abnormal'])
    disp.plot(cmap=plt.cm.Blues, values_format='.2f')  # Display as percentage
    plt.title('Confusion Matrix (Normalized)')
    plt.show()

    # Plot histogram of reconstruction errors
    plt.figure(figsize=(10, 6))
    plt.hist(sampled_array, bins=100, alpha=0.7, label='Normal')
    plt.hist(average_mse_abnormal, bins=100, alpha=0.7, label='Anomaly')
    plt.axvline(x=best_threshold, color='r', linestyle='--', label=f'Best Threshold = {best_threshold:.4f}')
    plt.xlabel('Mean Squared Error (MSE)', fontsize=18)
    plt.ylabel('Frequency',fontsize=18)
    plt.title('Histogram of Reconstruction Errors', fontsize=18)
    plt.legend()
    plt.show()

    # Classification report
    report = classification_report(y_true, y_pred, target_names=['Normal', 'Abnormal'], output_dict=True)
    report_df = pd.DataFrame(report).transpose()
    print("Classification Report Table:")
    print(report_df)

    # Metrics dictionary including True Negatives
    metrics = {
        'True Negatives': tn,
        'False Positives': fp,
        'False Negatives': fn,
        'True Positives': tp,
        'precision': precision[best_idx],
        'recall': recall[best_idx],
        'f1-score': f1_scores[best_idx],
        'roc_auc': roc_auc
    }
    
    return metrics, cm_normalized, report_df , best_threshold



def plot_loss(history):
    plt.plot(history.history['loss'])
    plt.plot(history.history['val_loss'])
    plt.title('Model loss')
    plt.ylabel('Loss')
    plt.xlabel('Epoch')
    plt.legend(['Train', 'Validation'], loc='upper left')
    plt.show()

def calculate_mse(model, data):
    predictions = model.predict(data)
    return np.mean(np.power(data - predictions, 2), axis=(1, 2, 3))
