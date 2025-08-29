
import multiprocessing as mp
import time

def square(x):
    return x * x

def main():
   
    numbers = list(range(1, 1_000_001))  
    
    start = time.perf_counter()
    with mp.Pool(processes=mp.cpu_count()) as pool:  
        results = pool.map(square, numbers)
    end = time.perf_counter()
    
    print(f"First 10 results: {results[:10]}")
    print(f"Time taken with Pool & {mp.cpu_count()} processes: {end - start:.2f} seconds")

if __name__ == "__main__":
    main()
