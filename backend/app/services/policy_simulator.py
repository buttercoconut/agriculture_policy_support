# Simulation service for policy impact
import numpy as np
from typing import Dict

class PolicySimulator:
    """Simple linear regression based simulator.
    Inputs: policy attributes (budget, sector, duration)
    Output: projected benefit score (0-100)
    """

    def __init__(self):
        # Dummy coefficients for demonstration
        self.coeffs = {
            "budget": 0.00001,
            "duration": 0.5,
            "sector_factor": {
                "농업": 1.0,
                "수산업": 0.8,
                "축산업": 0.9,
            },
        }

    def simulate(self, policy: Dict) -> float:
        budget = policy.get("budget", 0)
        duration = (policy.get("end_date") - policy.get("effective_date")).days / 365 if policy.get("end_date") else 1
        sector = policy.get("sector", "농업")
        sector_factor = self.coeffs["sector_factor"].get(sector, 0.7)
        # Simple formula: benefit = a*budget + b*duration + c*sector_factor
        benefit = self.coeffs["budget"] * budget + self.coeffs["duration"] * duration + sector_factor * 20
        return float(np.clip(benefit, 0, 100))

# Example usage
if __name__ == "__main__":
    sim = PolicySimulator()
    sample = {
        "budget": 5000000,
        "effective_date": np.datetime64("2024-01-01"),
        "end_date": np.datetime64("2025-12-31"),
        "sector": "농업",
    }
    print("Projected benefit:", sim.simulate(sample))
