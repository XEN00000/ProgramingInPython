"""K-means clustering using pure Python.

This program groups multidimensional data from a CSV file using the k-means
clustering algorithm. The program reports cluster sizes, the number of
algorithm iterations, and the final within-cluster sum of squares.
"""

import csv
import os
import math
import random
from typing import List, Tuple

# Użycie typowania (type hinting) poprawia czytelność
Point = List[float]
Dataset = List[Point]

def load_data(filename: str) -> Dataset:
    """Wczytuje dane z pliku CSV i konwertuje je na liczby zmiennoprzecinkowe.

    Args:
        filename (str): Ścieżka do pliku CSV.

    Returns:
        Dataset: Lista punktów (list), gdzie każdy punkt to lista liczb.
    """
    dataset = []
    # Poprawne i bezpieczne otwieranie pliku
    with open(filename, "r", newline="") as file:
        data_reader = csv.reader(file)
        for row in data_reader:
            # Konwersja każdego elementu na float od razu po wczytaniu
            point = [float(value) for value in row]
            dataset.append(point)
    return dataset

def calculate_normalization_stats(data: Dataset) -> List[Tuple[float, float]]:
    """Oblicza wartości minimalne i maksymalne dla każdej kolumny (cechy).

    Robimy to tylko raz, aby uniknąć wielokrotnego przeliczania w pętli,
    co drastycznie poprawia wydajność.

    Args:
        data (Dataset): Surowy zbiór danych.

    Returns:
        List[Tuple[float, float]]: Lista krotek (min, max) dla każdej kolumny.
    """
    # Transpozycja danych, aby łatwo operować na kolumnach
    columns = zip(*data)
    stats = []
    for column in columns:
        min_val = min(column)
        max_val = max(column)
        stats.append((min_val, max_val))
    return stats

def normalize_data(data: Dataset, stats: List[Tuple[float, float]]) -> Dataset:
    """Normalizuje cały zbiór danych na podstawie wcześniej obliczonych statystyk."""
    normalized_dataset = []
    for point in data:
        normalized_point = []
        # Użycie enumerate dla czytelniejszego dostępu do indeksu
        for i, value in enumerate(point):
            min_val, max_val = stats[i]
            value_range = max_val - min_val
            # Unikamy dzielenia przez zero, jeśli wszystkie wartości w kolumnie są takie same
            if value_range == 0:
                normalized_value = 0.0
            else:
                normalized_value = (value - min_val) / value_range  # Normalizacja
            normalized_point.append(normalized_value)
        normalized_dataset.append(normalized_point)
    return normalized_dataset

def euclidean_distance(point1: Point, point2: Point) -> float:
    """Oblicza dystans euklidesowy między dwoma punktami."""
    # Użycie wyrażenia generatorowego - bardziej zwięzłe i wydajne
    sum_of_squares = sum((p1 - p2) ** 2 for p1, p2 in zip(point1, point2))
    return math.sqrt(sum_of_squares)

def initialize_centers(data: Dataset, n_clusters: int) -> Dataset:
    """Inicjalizuje centra klastrów przez losowy wybór punktów z danych."""
    return random.sample(data, n_clusters)

def assign_clusters(data: Dataset, centers: Dataset) -> Tuple[List[int], float]:
    """Przypisuje każdy punkt do najbliższego centrum i oblicza WCSS."""
    labels = []
    wcss = 0.0
    for point in data:
        distances = [euclidean_distance(point, center) for center in centers]
        min_dist = min(distances)
        label = distances.index(min_dist)
        labels.append(label)
        wcss += min_dist**2
    return labels, wcss

def update_centers(data: Dataset, labels: List[int], n_clusters: int) -> Dataset:
    """Oblicza nowe pozycje centrów jako średnią punktów w klastrze."""
    new_centers = []
    num_dimensions = len(data[0]) if data else 0

    for i in range(n_clusters):
        # Znajdź wszystkie punkty należące do danego klastra
        cluster_points = [point for j, point in enumerate(data) if labels[j] == i]

        if not cluster_points:
            # Jeśli klaster jest pusty, losowo wybierz nowy punkt jako centrum
            # To rzadki przypadek, ale zabezpiecza przed błędem
            new_centers.append(random.choice(data))
            continue

        # Oblicz średnią dla każdej współrzędnej
        cluster_columns = zip(*cluster_points)
        center_coords = [sum(column) / len(cluster_points) for column in cluster_columns]
        new_centers.append(center_coords)
        
    return new_centers

def kmeans(data: Dataset, n_clusters: int) -> Tuple[List[int], float, int]:
    """Główna funkcja wykonująca algorytm k-means."""
    centers = initialize_centers(data, n_clusters)
    old_labels = []
    n_iters = 0
    
    while True:
        n_iters += 1
        labels, wcss = assign_clusters(data, centers)
        
        if labels == old_labels:
            break
            
        centers = update_centers(data, labels, n_clusters)
        old_labels = labels
        
    return labels, wcss, n_iters

def print_results(labels: List[int], wcss: float, n_iters: int, n_clusters: int):
    """Wyświetla sformatowane wyniki działania algorytmu."""
    print("--- Wyniki grupowania K-means ---")
    print(f"Liczba iteracji: {n_iters}")
    print(f"Finalne WCSS: {wcss:.4f}\n")
    print("Rozmiary klastrów:")
    for i in range(n_clusters):
        count = labels.count(i)
        print(f"  Klaster {i + 1}: {count} punktów")

# --- Główna część skryptu ---
def main():
    """Główna funkcja sterująca programem."""
    FILENAME = os.path.join("Practice", "PracticeDatasets-20251017", "data.csv")
    N_CLUSTERS = 3

    try:
        raw_data = load_data(FILENAME)
        
        # 1. Oblicz statystyki do normalizacji (tylko raz!)
        normalization_stats = calculate_normalization_stats(raw_data)
        
        # 2. Znormalizuj cały zbiór danych
        normalized_data = normalize_data(raw_data, normalization_stats)

        # 3. Uruchom algorytm na znormalizowanych danych
        labels, wcss, n_iters = kmeans(normalized_data, N_CLUSTERS)
        
        # 4. Wyświetl wyniki
        print_results(labels, wcss, n_iters, N_CLUSTERS)
        
    except FileNotFoundError:
        print(f"Błąd: Nie znaleziono pliku '{FILENAME}'")
    except Exception as e:
        print(f"Wystąpił nieoczekiwany błąd: {e}")

# Dobra praktyka: uruchamiaj kod tylko wtedy, gdy plik jest wykonywany bezpośrednio
if __name__ == "__main__":
    main()