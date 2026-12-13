def calculate_real_probability(p_train: float, 
                               prior_train: float = 0.5, 
                               prior_real: float = 0.05) -> float:
    """
    Adjusts a predicted probability from a model trained on an artificially 
    sampled dataset to reflect the real-world population prevalence.

    A key assumption is  **Pure label shift.** P(x | y) has to be the same in
    the training data and the real population. Rebalancing by under- or oversampling
    on the outcome alone meets this. Sampling that also depended on other features
    (site, time period, case mix) would not.
    
    Parameters:
    -----------
    p_train : float
        The predicted probability output by the model (between 0.0 and 1.0).
    prior_train : float
        The prevalence of the positive class in the training dataset 
        (e.g., 0.5 for perfectly balanced data).
    prior_real : float
        The actual prevalence of the positive class in the real-world 
        target population (e.g., 0.05 for a 5% disease incidence).
        
    Returns:
    --------
    float
        The recalibrated probability adjusted for the real-world population.

   """
    
    # Handle edge cases to prevent division by zero or log issues
    if p_train <= 0.0:
        return 0.0
    if p_train >= 1.0:
        return 1.0
        
    # P(y=0) for train and real
    prior_train_neg = 1.0 - prior_train
    prior_real_neg = 1.0 - prior_real
    
    # Apply Bayesian prior correction formula
    numerator = p_train * (prior_real / prior_train)
    denominator = numerator + ((1.0 - p_train) * (prior_real_neg / prior_train_neg))
    
    p_real = numerator / denominator
    
    return p_real

# Example usage based on your scenario:
# Model trained on 50:50 data (prior_train = 0.5)
# Real world disease incidence is 5% (prior_real = 0.05)
# If the model outputs a probability of 0.8:
adjusted_prob = calculate_real_probability(p_train=0.8, prior_train=0.5, prior_real=0.05)
