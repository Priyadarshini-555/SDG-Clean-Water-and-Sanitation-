# -*- coding: utf-8 -*-
"""
Created on Sat Nov 29 09:50:36 2025

@author: priya
"""

import matplotlib.pyplot as plt

def sanitation_chart():
    years = [2015, 2017, 2019, 2021, 2023]
    sanitation_coverage = [40, 55, 70, 85, 95]
    plt.plot(years, sanitation_coverage, marker='o', color='green')
    plt.title("Sanitation Coverage in India (%)")
    plt.xlabel("Year")
    plt.ylabel("Coverage %")
    plt.show()

def water_availability_chart():
    states = ["UP", "MH", "TN", "WB", "RJ"]
    availability = [60, 75, 80, 55, 40]  # Example data
    plt.bar(states, availability, color='blue')
    plt.title("Clean Water Availability by State (%)")
    plt.xlabel("States")
    plt.ylabel("Availability %")
    plt.show()

def pollution_chart():
    sources = ["Industrial", "Agriculture", "Domestic", "Others"]
    contribution = [45, 25, 20, 10]
    plt.pie(contribution, labels=sources, autopct="%1.1f%%", startangle=90)
    plt.title("Sources of Water Pollution in India")
    plt.show()
