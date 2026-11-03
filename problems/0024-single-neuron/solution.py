import math

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
	# Your code here
	n = len(features)
	z = [sum(w*f for w,f in zip(weights, i)) + bias for i in features]
	prob = [1/(1+math.exp(-j)) for j in z]
	mse = (1/n)*(sum((p-t)**2 for p,t in zip(prob, labels)))
	return prob, mse
	
