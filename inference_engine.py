import json

class InferenceEngine:
    def __init__(self, rules_file):
        with open(rules_file, 'r', encoding='utf-8') as f:
            self.rules = json.load(f)
        self.facts = {}

    def infer(self, user_inputs):
        """Forward chaining to reach a legal verdict"""
        self.facts = user_inputs.copy()
        reasoning_chain = []
        
        new_facts_added = True
        while new_facts_added:
            new_facts_added = False
            for rule in self.rules:
                if rule.get('rule_name') in [r['name'] for r in reasoning_chain]:
                    continue
                
                if self._check_conditions(rule):
                    reasoning_chain.append({
                        'id': rule.get('rule_number'),
                        'name': rule.get('rule_name'),
                        'expl': rule.get('explanation'),
                        'fact': str(rule.get('result'))
                    })
                    
                    result = rule.get('result')
                    if isinstance(result, dict):
                        for fact, value in result.items():
                            if self.facts.get(fact) != value:
                                self.facts[fact] = value
                                new_facts_added = True
                    else:
                        # Final verdict string reached
                        return result, reasoning_chain, rule
                        
        return "INSUFFICIENT INFO", reasoning_chain, None

    def _check_conditions(self, rule):
        conditions = rule.get('trigger_condition', {})
        logic = rule.get('logic', 'AND')
        
        if not conditions:
            return False
            
        results = []
        for fact, target_value in conditions.items():
            current_value = self.facts.get(fact)
            
            if isinstance(target_value, str) and any(op in target_value for op in ['>', '<', '=', '>=', '<=']):
                if current_value is None:
                    results.append(False)
                    continue
                try:
                    num_val = float(current_value)
                    if target_value.startswith('>='): res = num_val >= float(target_value[2:])
                    elif target_value.startswith('<='): res = num_val <= float(target_value[2:])
                    elif target_value.startswith('>'): res = num_val > float(target_value[1:])
                    elif target_value.startswith('<'): res = num_val < float(target_value[1:])
                    elif target_value.startswith('='): res = num_val == float(target_value[1:])
                    else: res = False
                    results.append(res)
                except:
                    results.append(False)
            else:
                results.append(str(current_value) == str(target_value))
                
        return any(results) if logic == 'OR' else all(results)
