class PolicyEngine:
    def __init__(self, cost_weight: int = 80, quality_weight: int = 60, latency_weight: int = 70, auto_route: bool = True):
        self.cost_weight = cost_weight
        self.quality_weight = quality_weight
        self.latency_weight = latency_weight
        self.auto_route = auto_route

    def evaluate_routing_policy(self, complexity: str, requested_model: str, budget_exceeded: bool = False) -> bool:
        """
        Determines whether optimization/rerouting should be applied for a request.
        """
        if not self.auto_route:
            return False
            
        # If budget threshold is exceeded, force aggressive cost optimization
        if budget_exceeded:
            return True
            
        # If cost priority weight is high (>= 50), optimize simple and medium prompts
        if self.cost_weight >= 50:
            if complexity == "Simple":
                return True
            elif complexity == "Medium" and requested_model in ["claude-opus", "gpt-4o"]:
                return True
                
        return False
