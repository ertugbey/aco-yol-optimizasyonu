"""
Karınca Kolonisi Optimizasyonu (ACO) Algoritması
TSP (Traveling Salesman Problem) için uygulanmıştır
"""
import numpy as np
import random
from typing import List, Tuple, Dict
import copy

class AntColonyOptimization:
    """
    Karınca Kolonisi Optimizasyonu sınıfı
    """
    
    def __init__(self, distance_matrix: np.ndarray, 
                 alpha: float = 1.0, 
                 beta: float = 2.0,
                 evaporation_rate: float = 0.5,
                 Q: float = 100.0,
                 num_ants: int = 10,
                 num_iterations: int = 50):
        """
        Args:
            distance_matrix: Mesafe matrisi (n x n)
            alpha: Feromon önem katsayısı
            beta: Mesafe önem katsayısı
            evaporation_rate: Feromon buharlaşma oranı (0-1)
            Q: Feromon miktarı sabiti
            num_ants: Karınca sayısı
            num_iterations: İterasyon sayısı
        """
        self.distance_matrix = distance_matrix
        self.num_cities = len(distance_matrix)
        self.alpha = alpha
        self.beta = beta
        self.evaporation_rate = evaporation_rate
        self.Q = Q
        self.num_ants = num_ants
        self.num_iterations = num_iterations
        
        # Feromon matrisi (başlangıçta küçük bir değer)
        self.pheromone_matrix = np.ones((self.num_cities, self.num_cities)) * 0.1
        
        # Mesafe matrisinin tersi (heuristic bilgi)
        # Sıfır değerleri için büyük bir sayı kullan
        # Sıfıra bölme hatasını önlemek için küçük bir epsilon ekle
        epsilon = 1e-10
        safe_distance = np.where(distance_matrix > epsilon, distance_matrix, epsilon)
        self.heuristic_matrix = np.where(
            distance_matrix > epsilon,
            1.0 / safe_distance,
            1e10
        )
        
        # En iyi çözüm
        self.best_path = None
        self.best_distance = float('inf')
        self.convergence_history = []
    
    def calculate_path_distance(self, path: List[int]) -> float:
        """Bir yolun toplam mesafesini hesaplar"""
        total_distance = 0.0
        for i in range(len(path) - 1):
            total_distance += self.distance_matrix[path[i]][path[i + 1]]
        # Son şehirden başlangıç şehrine dönüş
        total_distance += self.distance_matrix[path[-1]][path[0]]
        return total_distance
    
    def select_next_city(self, current_city: int, unvisited: set) -> int:
        """
        Bir sonraki şehri seçer (olasılıksal seçim)
        """
        if not unvisited:
            return None
        
        # Olasılık hesaplama
        probabilities = []
        cities = list(unvisited)
        
        for city in cities:
            # Feromon ve heuristic bilgisini birleştir
            pheromone = self.pheromone_matrix[current_city][city] ** self.alpha
            heuristic = self.heuristic_matrix[current_city][city] ** self.beta
            probabilities.append(pheromone * heuristic)
        
        # Normalize et
        total = sum(probabilities)
        if total == 0:
            # Eşit olasılık
            probabilities = [1.0 / len(cities)] * len(cities)
        else:
            probabilities = [p / total for p in probabilities]
        
        # Olasılıksal seçim (roulette wheel)
        return np.random.choice(cities, p=probabilities)
    
    def construct_solution(self, start_city: int = 0) -> Tuple[List[int], float]:
        """
        Bir karınca için çözüm oluşturur
        """
        path = [start_city]
        unvisited = set(range(self.num_cities)) - {start_city}
        current_city = start_city
        
        while unvisited:
            next_city = self.select_next_city(current_city, unvisited)
            if next_city is None:
                break
            path.append(next_city)
            unvisited.remove(next_city)
            current_city = next_city
        
        distance = self.calculate_path_distance(path)
        return path, distance
    
    def update_pheromone(self, ant_paths: List[Tuple[List[int], float]]):
        """
        Feromon matrisini günceller
        """
        # Buharlaşma
        self.pheromone_matrix *= (1 - self.evaporation_rate)
        
        # Her karınca için feromon ekle
        for path, distance in ant_paths:
            pheromone_deposit = self.Q / distance
            
            for i in range(len(path) - 1):
                city_from = path[i]
                city_to = path[i + 1]
                self.pheromone_matrix[city_from][city_to] += pheromone_deposit
            
            # Son şehirden başlangıca dönüş
            self.pheromone_matrix[path[-1]][path[0]] += pheromone_deposit
    
    def solve(self, start_city: int = 0) -> Dict:
        """
        ACO algoritmasını çalıştırır
        
        Returns:
            En iyi yol, mesafe ve yakınsama geçmişi
        """
        self.best_path = None
        self.best_distance = float('inf')
        self.convergence_history = []
        
        for iteration in range(self.num_iterations):
            ant_paths = []
            
            # Her karınca için çözüm oluştur
            for ant in range(self.num_ants):
                path, distance = self.construct_solution(start_city)
                ant_paths.append((path, distance))
                
                # En iyi çözümü güncelle
                if distance < self.best_distance:
                    self.best_distance = distance
                    self.best_path = copy.deepcopy(path)
            
            # Feromon güncelle
            self.update_pheromone(ant_paths)
            
            # Yakınsama geçmişine ekle
            self.convergence_history.append(self.best_distance)
        
        return {
            'best_path': self.best_path,
            'best_distance': self.best_distance,
            'convergence_history': self.convergence_history
        }

