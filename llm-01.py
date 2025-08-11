import tensorflow as tf 
import nltk 
import numpy as np 
import pandas as pd

nltk.download('brown')
from nltk.corpus import brown
data = brown.sents()

print(data[:5])  # Display the first 5 sentences