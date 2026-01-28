import numpy as np

class UniversalDigitalTwin:
    """
    Generalized Kuramoto Model for Flow State Thermodynamics.
    """
    def __init__(self, n_oscillators=1000, dt=0.01):
        self.n = n_oscillators
        self.dt = dt
        self.omega = np.random.normal(1.0, 0.2, self.n)
        self.theta = np.random.uniform(0, 2*np.pi, self.n)
        
    def step(self, coupling_strength_K, drive_noise=0.0):
        # Calculate Order Parameter (Synchronization)
        z = np.mean(np.exp(1j * self.theta))
        r = np.abs(z)
        psi = np.angle(z)

        # Update Phases
        noise = np.random.normal(0, drive_noise, self.n)
        d_theta = self.omega + coupling_strength_K * r * np.sin(psi - self.theta) + noise
        self.theta += d_theta * self.dt
        
        # Dissipation = Variance of Phase Velocity
        dissipation = np.var(d_theta) 
        return r, dissipation

    def run_sweep(self):
        print(f"--- Universal Flow State Simulation (N={self.n}) ---")
        print(f"{'Coupling (K)':<15} | {'Coherence (r)':<15} | {'Dissipation (D)':<15}")
        print("-" * 50)
        
        for K in np.linspace(0, 5, 11):
            for _ in range(100): # Settle
                self.step(K, drive_noise=0.1)
            
            r_val, d_val = self.step(K, drive_noise=0.1)
            bar = "#" * int(r_val * 10)
            print(f"{K:<15.1f} | {r_val:<15.4f} | {d_val:<15.4f} {bar}")

if __name__ == "__main__":
    sim = UniversalDigitalTwin()
    sim.run_sweep()
