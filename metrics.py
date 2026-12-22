"""Simple metrics for fraud models."""
import numpy as np


def top_k(y_true, scores, k):
    """Return the true labels (1 = fraud) of the k riskiest transactions."""
    order = np.argsort(-np.asarray(scores), kind="stable")
    return np.asarray(y_true)[order[:k]]


def precision_at_k(y_true, scores, k):
    """Of the k transactions we checked, what share was really fraud?"""
    return top_k(y_true, scores, k).mean()


def recall_at_alert_rate(y_true, scores, alert_rate):
    """Of all the fraud, what share did we catch at this alert rate?"""
    k = round(alert_rate * len(y_true))
    return top_k(y_true, scores, k).sum() / np.sum(y_true)


def total_cost(y_true, scores, k, missed_cost=100, false_alarm_cost=5):
    """Cost of missed frauds plus cost of false alarms."""
    found = top_k(y_true, scores, k).sum()
    missed = np.sum(y_true) - found
    false_alarms = k - found
    return missed * missed_cost + false_alarms * false_alarm_cost
