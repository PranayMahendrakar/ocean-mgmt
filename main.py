#!/usr/bin/env python3
"""
Global Ocean Management System - Llama-Based Marine AI
Models marine ecosystems, human activities, and climate impacts for ocean management
Author: Pranay M
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich.markdown import Markdown
import json
from typing import List, Dict

console = Console()

OCEAN_REGIONS = ["North Atlantic", "South Atlantic", "North Pacific", "South Pacific",
                 "Indian Ocean", "Arctic", "Southern Ocean", "Mediterranean", "Caribbean"]

MARINE_RESOURCES = ["Fisheries", "Oil/Gas", "Minerals", "Shipping", "Tourism", 
                    "Aquaculture", "Renewable Energy", "Biodiversity"]


class GlobalOceanManagementSystem:
    def __init__(self, model: str = "llama3.2"):
        self.model = model
        self.current_region = None
        self.ecosystem_models = {}
        self.management_plans = []
    
    def model_ecosystem(self, region: str, parameters: dict) -> dict:
        prompt = f"""Model the marine ecosystem for {region}.

Parameters:
{json.dumps(parameters, indent=2)}

Return JSON:
{{
    "region": "{region}",
    "ecosystem_model": {{
        "physical_environment": {{
            "temperature_range": "min-max °C",
            "salinity": "range PSU",
            "currents": ["major currents"],
            "depth_zones": ["zones present"],
            "seasonal_patterns": "description"
        }},
        "biological_components": {{
            "primary_producers": ["phytoplankton types"],
            "key_species": [
                {{
                    "species": "name",
                    "role": "ecological role",
                    "population_status": "healthy/declining/endangered",
                    "commercial_value": "high/medium/low/none"
                }}
            ],
            "food_web": {{
                "trophic_levels": ["levels"],
                "keystone_species": ["species"],
                "apex_predators": ["species"]
            }},
            "biodiversity_index": 0.75
        }},
        "ecosystem_services": {{
            "carbon_sequestration": "tons CO2/year",
            "fish_production": "tons/year",
            "coastal_protection": "assessment",
            "tourism_value": "USD/year"
        }},
        "health_indicators": {{
            "overall_health": "good/fair/poor",
            "trend": "improving/stable/declining",
            "key_stressors": ["stressors"],
            "resilience": "high/medium/low"
        }}
    }},
    "climate_projections": {{
        "temperature_change": "+X°C by 2050",
        "acidification": "pH change",
        "sea_level_rise": "meters",
        "impact_on_species": ["expected impacts"]
    }},
    "human_activities": {{
        "fishing_pressure": {{
            "intensity": "high/medium/low",
            "sustainability": "assessment",
            "key_fisheries": ["fisheries"]
        }},
        "pollution_sources": ["sources"],
        "shipping_traffic": "intensity",
        "extraction_activities": ["types"]
    }},
    "management_status": {{
        "protected_areas": "percentage",
        "management_effectiveness": "score",
        "enforcement_capacity": "assessment"
    }}
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        result = self._parse_json(response['message']['content'])
        self.ecosystem_models[region] = result
        return result
    
    def optimize_resource_management(self, region: str, objectives: List[str]) -> dict:
        prompt = f"""Optimize ocean resource management for {region}.

Objectives: {objectives}
Ecosystem Data: {json.dumps(self.ecosystem_models.get(region, {}), indent=2)[:2000]}

Return JSON:
{{
    "optimization_results": {{
        "region": "{region}",
        "objectives": {json.dumps(objectives)},
        "optimization_approach": "description"
    }},
    "fisheries_management": {{
        "sustainable_yield": {{
            "species": {{"MSY": "tons/year", "current_catch": "tons"}},
        }},
        "seasonal_closures": ["recommended closures"],
        "gear_restrictions": ["recommended restrictions"],
        "quota_allocation": {{"commercial": "%", "artisanal": "%", "recreational": "%"}},
        "no_take_zones": ["recommended areas"]
    }},
    "spatial_planning": {{
        "marine_protected_areas": [
            {{
                "name": "proposed MPA",
                "area": "km²",
                "protection_level": "no-take/limited-use/multiple-use",
                "rationale": "why here",
                "biodiversity_benefit": "expected improvement"
            }}
        ],
        "activity_zones": {{
            "conservation": ["areas"],
            "sustainable_fishing": ["areas"],
            "shipping_lanes": ["corridors"],
            "energy_development": ["areas"]
        }}
    }},
    "pollution_control": {{
        "priority_sources": ["sources to address"],
        "reduction_targets": {{"source": "target"}},
        "mitigation_measures": ["measures"]
    }},
    "climate_adaptation": {{
        "vulnerable_areas": ["areas at risk"],
        "adaptation_strategies": ["strategies"],
        "species_protection": ["vulnerable species measures"]
    }},
    "trade_off_analysis": {{
        "economic_vs_ecological": "balance assessment",
        "stakeholder_impacts": {{"group": "impact"}},
        "optimal_balance": "recommendation"
    }},
    "implementation_roadmap": [
        {{
            "phase": 1,
            "timeline": "years",
            "actions": ["actions"],
            "cost": "USD",
            "expected_outcomes": ["outcomes"]
        }}
    ],
    "monitoring_framework": {{
        "indicators": ["what to monitor"],
        "frequency": "how often",
        "adaptive_triggers": ["when to adjust"]
    }}
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        result = self._parse_json(response['message']['content'])
        self.management_plans.append(result)
        return result
    
    def assess_climate_impact(self, region: str, scenario: str = "RCP4.5") -> dict:
        prompt = f"""Assess climate change impacts on ocean ecosystem.

Region: {region}
Climate Scenario: {scenario}

Return JSON:
{{
    "climate_assessment": {{
        "region": "{region}",
        "scenario": "{scenario}",
        "time_horizons": ["2030", "2050", "2100"]
    }},
    "physical_changes": {{
        "temperature": {{"2030": "+X°C", "2050": "+Y°C", "2100": "+Z°C"}},
        "acidification": {{"2030": "pH", "2050": "pH", "2100": "pH"}},
        "oxygen_levels": {{"change": "direction", "dead_zones": "expansion"}},
        "circulation_changes": ["expected changes"]
    }},
    "biological_impacts": {{
        "species_range_shifts": [
            {{
                "species": "name",
                "current_range": "description",
                "projected_shift": "direction/distance",
                "confidence": "high/medium/low"
            }}
        ],
        "extinction_risk": [
            {{
                "species": "name",
                "current_status": "status",
                "future_risk": "increased/stable/decreased"
            }}
        ],
        "ecosystem_shifts": ["expected transitions"],
        "coral_reef_status": "projection"
    }},
    "fisheries_impacts": {{
        "catch_potential_change": "percentage",
        "species_composition": "how it changes",
        "economic_impact": "USD",
        "food_security": "assessment"
    }},
    "coastal_community_impacts": {{
        "vulnerable_communities": ["communities"],
        "livelihoods_affected": "number of people",
        "adaptation_needs": ["needs"]
    }},
    "tipping_points": [
        {{
            "tipping_point": "description",
            "threshold": "when triggered",
            "consequences": "impacts",
            "reversibility": "reversible/irreversible"
        }}
    ],
    "adaptation_options": [
        {{
            "option": "description",
            "effectiveness": "high/medium/low",
            "cost": "USD",
            "co_benefits": ["benefits"]
        }}
    ]
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def analyze_human_impact(self, activities: List[str], region: str) -> dict:
        prompt = f"""Analyze impacts of human activities on ocean ecosystem.

Activities: {activities}
Region: {region}

Return JSON:
{{
    "impact_assessment": {{
        "region": "{region}",
        "activities_analyzed": {json.dumps(activities)}
    }},
    "activity_impacts": [
        {{
            "activity": "activity name",
            "direct_impacts": ["immediate effects"],
            "indirect_impacts": ["cascading effects"],
            "spatial_extent": "local/regional/global",
            "temporal_extent": "short/medium/long term",
            "severity": "critical/high/moderate/low",
            "cumulative": "interacts with other stressors"
        }}
    ],
    "ecosystem_responses": {{
        "biodiversity": "impact on diversity",
        "productivity": "impact on ecosystem productivity",
        "resilience": "impact on ecosystem resilience",
        "services": "impact on ecosystem services"
    }},
    "cumulative_impact_score": 65,
    "most_impacted": {{
        "species": ["most affected species"],
        "habitats": ["most affected habitats"],
        "areas": ["most affected areas"]
    }},
    "mitigation_priorities": [
        {{
            "priority": 1,
            "activity": "to address",
            "mitigation": "recommended action",
            "effectiveness": "expected improvement",
            "feasibility": "high/medium/low"
        }}
    ],
    "sustainable_alternatives": [
        {{
            "current_practice": "harmful practice",
            "alternative": "sustainable option",
            "transition_support": "what's needed"
        }}
    ]
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def design_mpa(self, region: str, objectives: List[str]) -> dict:
        prompt = f"""Design a Marine Protected Area network.

Region: {region}
Objectives: {objectives}

Return JSON:
{{
    "mpa_network_design": {{
        "region": "{region}",
        "network_name": "proposed name",
        "total_area": "km²",
        "coverage_percentage": "% of regional waters"
    }},
    "protected_areas": [
        {{
            "name": "MPA name",
            "coordinates": "lat/long",
            "area": "km²",
            "protection_level": "no-take/highly protected/general use",
            "key_features": ["what it protects"],
            "ecological_importance": "description",
            "connectivity": "role in network"
        }}
    ],
    "network_properties": {{
        "representativeness": "habitats represented",
        "connectivity": "ecological connectivity",
        "replication": "redundancy in protection",
        "adequacy": "size relative to needs"
    }},
    "zoning_plan": {{
        "core_zones": ["strictly protected"],
        "buffer_zones": ["limited activities"],
        "sustainable_use_zones": ["managed activities"]
    }},
    "governance": {{
        "management_authority": "who manages",
        "stakeholder_engagement": "how communities involved",
        "enforcement": "how enforced",
        "funding_mechanism": "how funded"
    }},
    "expected_outcomes": {{
        "biodiversity": "expected improvement",
        "fisheries_spillover": "benefit to fishing",
        "carbon": "sequestration benefit",
        "tourism": "economic benefit"
    }},
    "implementation": {{
        "timeline": "phases",
        "cost": "USD",
        "challenges": ["anticipated challenges"],
        "success_factors": ["key requirements"]
    }}
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def _parse_json(self, content: str) -> dict:
        try:
            start = content.find('{')
            end = content.rfind('}') + 1
            if start != -1 and end > start:
                return json.loads(content[start:end])
        except:
            pass
        return {"raw_response": content}


def display_menu():
    table = Table(title="🌊 Global Ocean Management System", show_header=True)
    table.add_column("Option", style="cyan", width=6)
    table.add_column("Feature", style="green")
    table.add_column("Description", style="white")
    
    table.add_row("1", "Model Ecosystem", "Model marine ecosystem")
    table.add_row("2", "Optimize Management", "Optimize resource management")
    table.add_row("3", "Climate Impact", "Assess climate impacts")
    table.add_row("4", "Human Impact", "Analyze human activities")
    table.add_row("5", "Design MPA", "Design protected areas")
    table.add_row("6", "View Regions", "List ocean regions")
    table.add_row("0", "Exit", "Close application")
    
    console.print(table)


def main():
    console.print(Panel.fit(
        "[bold blue]🌊 Global Ocean Management System[/bold blue]\n"
        "[green]AI-Powered Marine Ecosystem & Resource Optimization[/green]\n"
        "[dim]Author: Pranay M[/dim]",
        border_style="blue"
    ))
    
    system = GlobalOceanManagementSystem()
    
    while True:
        display_menu()
        choice = Prompt.ask("\n[cyan]Select option[/cyan]", default="0")
        
        if choice == "0":
            console.print("[yellow]Goodbye! Protect our oceans! 🌊[/yellow]")
            break
        
        elif choice == "6":
            console.print("\n[bold]Ocean Regions:[/bold]")
            for i, region in enumerate(OCEAN_REGIONS, 1):
                console.print(f"  {i}: {region}")
            continue
        
        with console.status("[bold green]Analyzing ocean systems..."):
            if choice == "1":
                region = Prompt.ask("Region", default="North Atlantic")
                params = {"temperature": "15-20°C", "focus": "fisheries"}
                result = system.model_ecosystem(region, params)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="🐋 Ecosystem Model"))
            
            elif choice == "2":
                region = Prompt.ask("Region", default="North Pacific")
                objectives = Prompt.ask("Objectives", default="sustainability,biodiversity,economy").split(",")
                result = system.optimize_resource_management(region, objectives)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="⚙️ Optimization Results"))
            
            elif choice == "3":
                region = Prompt.ask("Region", default="Caribbean")
                scenario = Prompt.ask("Climate scenario", default="RCP4.5")
                result = system.assess_climate_impact(region, scenario)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="🌡️ Climate Impact"))
            
            elif choice == "4":
                region = Prompt.ask("Region", default="Mediterranean")
                activities = Prompt.ask("Activities", default="fishing,shipping,tourism").split(",")
                result = system.analyze_human_impact(activities, region)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="👥 Human Impact"))
            
            elif choice == "5":
                region = Prompt.ask("Region", default="South Pacific")
                objectives = Prompt.ask("MPA objectives", default="biodiversity,fisheries").split(",")
                result = system.design_mpa(region, objectives)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="🏝️ MPA Design"))
        
        console.print("\n" + "="*60)


if __name__ == "__main__":
    main()
