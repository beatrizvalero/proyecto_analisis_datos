import pandas as pd
import json
import os
from datetime import datetime
from plyer import notification
from time import sleep
from clases import Medicina


med1 = Medicina("levotiroxina", 0.05, "mg")
med2 = Medicina("ibuprofeno", 400, "mg")
med3 = Medicina("omeprazol", 20, "mg")

med1.tomar()