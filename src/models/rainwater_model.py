"""Rainwater harvesting calculation models and analysis"""

import pandas as pd
import numpy as np
import math
from datetime import datetime, timedelta
import logging

class RainwaterCalculator:
    """Main class for rainwater harvesting calculations"""
    
    def __init__(self):
        self.runoff_coefficients = {
            'concrete': 0.9,
            'tiles': 0.85,
            'metal_sheet': 0.95,
            'asphalt': 0.85,
            'gravel': 0.4,
            'grass': 0.3
        }
        
        self.filtration_efficiency = {
            'basic': 0.85,
            'sand_filter': 0.90,
            'carbon_filter': 0.95,
            'uv_treatment': 0.99
        }
    
    def calculate_harvest_potential(self, rooftop_area, annual_rainfall, runoff_coeff=0.8):
        """Calculate rainwater harvest potential"""
        try:
            # Basic calculation: Area (m²) × Rainfall (mm) × Runoff coefficient
            # Convert mm to m: divide by 1000, result in cubic meters
            harvest_cubic_meters = (rooftop_area * annual_rainfall * runoff_coeff) / 1000
            
            # Convert to liters (1 cubic meter = 1000 liters)
            harvest_liters = harvest_cubic_meters * 1000
            
            return {
                'harvest_cubic_meters': harvest_cubic_meters,
                'harvest_liters': harvest_liters,
                'daily_average': harvest_liters / 365,
                'monthly_average': harvest_liters / 12
            }
            
        except Exception as e:
            logging.error(f"Error calculating harvest potential: {str(e)}")
            return None
    
    def calculate_monthly_harvest(self, rooftop_area, monthly_rainfall, runoff_coeff=0.8):
        """Calculate monthly harvest breakdown"""
        try:
            monthly_harvest = {}
            
            for month, rainfall in monthly_rainfall.items():
                harvest = (rooftop_area * rainfall * runoff_coeff) / 1000 * 1000  # Convert to liters
                monthly_harvest[month] = harvest
            
            return monthly_harvest
            
        except Exception as e:
            logging.error(f"Error calculating monthly harvest: {str(e)}")
            return None
    
    def design_storage_system(self, monthly_harvest, usage_pattern='uniform'):
        """Design storage system based on harvest and usage patterns"""
        try:
            if not monthly_harvest:
                return None
            
            max_monthly_harvest = max(monthly_harvest.values())
            min_monthly_harvest = min(monthly_harvest.values())
            total_annual_harvest = sum(monthly_harvest.values())
            
            # Calculate required storage capacity
            if usage_pattern == 'uniform':
                # Uniform usage throughout year
                monthly_usage = total_annual_harvest / 12
                storage_needed = max(0, max_monthly_harvest - monthly_usage)
            elif usage_pattern == 'seasonal':
                # Higher usage in dry months
                storage_needed = max_monthly_harvest * 0.8
            else:
                # Conservative approach
                storage_needed = max_monthly_harvest
            
            # Add safety factor
            recommended_capacity = storage_needed * 1.2
            
            # Tank sizing recommendations
            tank_options = self._get_tank_options(recommended_capacity)
            
            return {
                'recommended_capacity': recommended_capacity,
                'max_monthly_harvest': max_monthly_harvest,
                'min_monthly_harvest': min_monthly_harvest,
                'storage_utilization': (storage_needed / max_monthly_harvest) * 100,
                'tank_options': tank_options,
                'overflow_months': [month for month, harvest in monthly_harvest.items() 
                                  if harvest > recommended_capacity]
            }
            
        except Exception as e:
            logging.error(f"Error designing storage system: {str(e)}")
            return None
    
    def _get_tank_options(self, capacity):
        """Get tank size options based on capacity"""
        standard_sizes = [500, 1000, 2000, 5000, 10000, 15000, 20000, 30000, 50000]
        
        options = []
        for size in standard_sizes:
            if size >= capacity:
                options.append({
                    'capacity': size,
                    'material': 'Polyethylene' if size <= 10000 else 'Concrete',
                    'estimated_cost': self._estimate_tank_cost(size),
                    'dimensions': self._get_tank_dimensions(size)
                })
                if len(options) >= 3:  # Provide top 3 options
                    break
        
        return options
    
    def _estimate_tank_cost(self, capacity):
        """Estimate tank cost based on capacity"""
        if capacity <= 1000:
            cost_per_liter = 60
        elif capacity <= 5000:
            cost_per_liter = 50
        elif capacity <= 10000:
            cost_per_liter = 45
        else:
            cost_per_liter = 40
        
        return capacity * cost_per_liter
    
    def _get_tank_dimensions(self, capacity):
        """Get typical tank dimensions"""
        if capacity <= 1000:
            return "1.2m × 1.2m × 0.7m"
        elif capacity <= 2000:
            return "1.5m × 1.5m × 0.9m"
        elif capacity <= 5000:
            return "2.0m × 2.0m × 1.25m"
        elif capacity <= 10000:
            return "2.5m × 2.5m × 1.6m"
        else:
            return "3.0m × 3.0m × custom height"
    
    def calculate_first_flush_diverter(self, rooftop_area, diverter_capacity_per_sqm=1.5):
        """Calculate first flush diverter requirements"""
        try:
            # Recommended: 1-2mm of rainfall per square meter of roof area
            required_capacity = rooftop_area * diverter_capacity_per_sqm
            
            # Standard diverter sizes
            standard_sizes = [50, 100, 200, 500, 1000, 2000]
            recommended_size = min([size for size in standard_sizes if size >= required_capacity],
                                 default=standard_sizes[-1])
            
            return {
                'required_capacity': required_capacity,
                'recommended_size': recommended_size,
                'purpose': 'Remove initial contaminated runoff',
                'estimated_cost': recommended_size * 15  # ₹15 per liter capacity
            }
            
        except Exception as e:
            logging.error(f"Error calculating first flush diverter: {str(e)}")
            return None
    
    def design_filtration_system(self, daily_usage, water_quality_requirements='basic'):
        """Design filtration system based on usage and quality requirements"""
        try:
            filtration_stages = []
            
            # Pre-filtration (always required)
            filtration_stages.append({
                'stage': 'Pre-filtration',
                'component': 'Leaf screen and debris filter',
                'cost': 2000,
                'efficiency': 0.70
            })
            
            if water_quality_requirements in ['basic', 'drinking', 'premium']:
                filtration_stages.append({
                    'stage': 'Primary filtration',
                    'component': 'Sand and gravel filter',
                    'cost': 8000,
                    'efficiency': 0.85
                })
            
            if water_quality_requirements in ['drinking', 'premium']:
                filtration_stages.append({
                    'stage': 'Secondary filtration',
                    'component': 'Activated carbon filter',
                    'cost': 12000,
                    'efficiency': 0.95
                })
            
            if water_quality_requirements == 'premium':
                filtration_stages.append({
                    'stage': 'Disinfection',
                    'component': 'UV sterilization system',
                    'cost': 15000,
                    'efficiency': 0.99
                })
            
            total_cost = sum(stage['cost'] for stage in filtration_stages)
            overall_efficiency = np.prod([stage['efficiency'] for stage in filtration_stages])
            
            return {
                'filtration_stages': filtration_stages,
                'total_cost': total_cost,
                'overall_efficiency': overall_efficiency,
                'maintenance_cost_annual': total_cost * 0.1,  # 10% of system cost
                'expected_lifespan': '5-10 years'
            }
            
        except Exception as e:
            logging.error(f"Error designing filtration system: {str(e)}")
            return None
    
    def calculate_pump_requirements(self, storage_capacity, building_height, daily_usage):
        """Calculate pump system requirements"""
        try:
            # Calculate head requirements
            static_head = building_height * 3  # 3m per floor
            friction_head = 5  # Assume 5m for pipe friction
            pressure_head = 10  # 10m for adequate pressure
            total_head = static_head + friction_head + pressure_head
            
            # Calculate flow rate (peak demand assumption: 25% of daily usage in 2 hours)
            peak_flow_lph = daily_usage * 0.25 / 2  # Liters per hour
            peak_flow_lpm = peak_flow_lph / 60  # Liters per minute
            
            # Determine pump specifications
            if peak_flow_lpm <= 20:
                pump_hp = 0.5
                pump_cost = 12000
            elif peak_flow_lpm <= 40:
                pump_hp = 0.75
                pump_cost = 15000
            else:
                pump_hp = 1.0
                pump_cost = 20000
            
            # Pressure tank sizing (20% of daily usage)
            pressure_tank_size = daily_usage * 0.2
            pressure_tank_cost = pressure_tank_size * 25  # ₹25 per liter
            
            return {
                'pump_hp': pump_hp,
                'pump_cost': pump_cost,
                'total_head': total_head,
                'peak_flow_lpm': peak_flow_lpm,
                'pressure_tank_size': pressure_tank_size,
                'pressure_tank_cost': pressure_tank_cost,
                'total_pump_system_cost': pump_cost + pressure_tank_cost + 5000,  # +5000 for installation
                'electrical_requirement': f"{pump_hp * 0.75} kW"
            }
            
        except Exception as e:
            logging.error(f"Error calculating pump requirements: {str(e)}")
            return None
    
    def perform_cost_benefit_analysis(self, system_costs, annual_harvest, municipal_water_cost, 
                                    maintenance_rate=0.05, discount_rate=0.08, project_life=20):
        """Perform comprehensive cost-benefit analysis"""
        try:
            # Calculate costs
            initial_investment = sum(system_costs.values())
            annual_maintenance = initial_investment * maintenance_rate
            
            # Calculate benefits
            annual_water_savings = (annual_harvest / 1000) * municipal_water_cost  # Convert to ₹
            
            # Additional benefits (environmental and social)
            groundwater_conservation_benefit = annual_water_savings * 0.2  # 20% additional value
            flood_reduction_benefit = 2000  # Fixed annual benefit
            
            total_annual_benefits = (annual_water_savings + groundwater_conservation_benefit + 
                                   flood_reduction_benefit)
            
            # Financial metrics
            net_annual_benefit = total_annual_benefits - annual_maintenance
            payback_period = initial_investment / net_annual_benefit if net_annual_benefit > 0 else float('inf')
            roi = (net_annual_benefit / initial_investment) * 100 if initial_investment > 0 else 0
            
            # Calculate NPV
            npv = -initial_investment
            for year in range(1, project_life + 1):
                npv += net_annual_benefit / ((1 + discount_rate) ** year)
            
            # Generate cash flow
            cash_flow = []
            cumulative_cost = initial_investment
            cumulative_benefit = 0
            
            for year in range(1, project_life + 1):
                cumulative_cost += annual_maintenance
                cumulative_benefit += total_annual_benefits
                net_cash_flow = cumulative_benefit - cumulative_cost
                
                cash_flow.append({
                    'year': year,
                    'cumulative_cost': cumulative_cost,
                    'cumulative_benefit': cumulative_benefit,
                    'net_cash_flow': net_cash_flow
                })
            
            return {
                'initial_investment': initial_investment,
                'annual_maintenance': annual_maintenance,
                'annual_water_savings': annual_water_savings,
                'total_annual_benefits': total_annual_benefits,
                'net_annual_benefit': net_annual_benefit,
                'payback_period': payback_period,
                'roi_percentage': roi,
                'npv': npv,
                'cash_flow': cash_flow,
                'break_even_year': next((cf['year'] for cf in cash_flow if cf['net_cash_flow'] > 0), None)
            }
            
        except Exception as e:
            logging.error(f"Error in cost-benefit analysis: {str(e)}")
            return None
    
    def assess_site_suitability(self, site_parameters):
        """Assess site suitability for rainwater harvesting"""
        try:
            score = 0
            max_score = 100
            
            # Rooftop area assessment (30 points)
            area = site_parameters.get('rooftop_area', 0)
            if area >= 200:
                score += 30
            elif area >= 100:
                score += 25
            elif area >= 50:
                score += 20
            else:
                score += 15
            
            # Rainfall assessment (30 points)
            rainfall = site_parameters.get('annual_rainfall', 0)
            if rainfall >= 2000:
                score += 30
            elif rainfall >= 1500:
                score += 25
            elif rainfall >= 1000:
                score += 20
            elif rainfall >= 500:
                score += 15
            else:
                score += 5
            
            # Soil conditions (20 points)
            soil_type = site_parameters.get('soil_type', 'unknown')
            soil_scores = {
                'sandy': 20, 'loam': 18, 'mixed': 15, 'clay': 12, 'rocky': 10
            }
            score += soil_scores.get(soil_type.lower(), 5)
            
            # Drainage conditions (20 points)
            drainage = site_parameters.get('drainage_condition', 'unknown')
            drainage_scores = {
                'good': 20, 'moderate': 15, 'poor': 10, 'no drainage': 5
            }
            score += drainage_scores.get(drainage.lower(), 5)
            
            # Determine suitability category
            if score >= 80:
                category = 'Highly Suitable'
                recommendations = ['Proceed with full system implementation']
            elif score >= 60:
                category = 'Moderately Suitable'
                recommendations = ['Consider system optimization', 'May require drainage improvements']
            elif score >= 40:
                category = 'Marginally Suitable'
                recommendations = ['Significant modifications required', 'Consider smaller scale system']
            else:
                category = 'Not Suitable'
                recommendations = ['Site not recommended for RWHS', 'Consider alternative water sources']
            
            return {
                'suitability_score': score,
                'max_score': max_score,
                'suitability_percentage': (score / max_score) * 100,
                'category': category,
                'recommendations': recommendations,
                'score_breakdown': {
                    'rooftop_area': min(30, area // 10 * 5),
                    'rainfall': min(30, rainfall // 100 * 2),
                    'soil_conditions': soil_scores.get(soil_type.lower(), 5),
                    'drainage': drainage_scores.get(drainage.lower(), 5)
                }
            }
            
        except Exception as e:
            logging.error(f"Error assessing site suitability: {str(e)}")
            return None
    
    def generate_implementation_plan(self, system_specs):
        """Generate implementation plan and timeline"""
        try:
            phases = [
                {
                    'phase_name': 'Planning & Design',
                    'duration_weeks': 2,
                    'activities': [
                        'Detailed site survey',
                        'System design and engineering',
                        'Permit applications',
                        'Contractor selection'
                    ],
                    'cost_percentage': 10
                },
                {
                    'phase_name': 'Procurement',
                    'duration_weeks': 1,
                    'activities': [
                        'Purchase tanks and components',
                        'Quality inspection',
                        'Delivery coordination'
                    ],
                    'cost_percentage': 60
                },
                {
                    'phase_name': 'Installation',
                    'duration_weeks': 2,
                    'activities': [
                        'Tank installation',
                        'Piping and plumbing',
                        'Electrical connections',
                        'System testing'
                    ],
                    'cost_percentage': 25
                },
                {
                    'phase_name': 'Commissioning',
                    'duration_weeks': 1,
                    'activities': [
                        'System commissioning',
                        'User training',
                        'Documentation handover',
                        'Warranty activation'
                    ],
                    'cost_percentage': 5
                }
            ]
            
            # Calculate timeline and costs
            total_weeks = sum(phase['duration_weeks'] for phase in phases)
            total_cost = system_specs.get('total_system_cost', 0)
            
            current_week = 0
            for phase in phases:
                phase['start_week'] = current_week
                phase['end_week'] = current_week + phase['duration_weeks']
                phase['cost'] = total_cost * (phase['cost_percentage'] / 100)
                current_week += phase['duration_weeks']
            
            return {
                'total_duration_weeks': total_weeks,
                'total_cost': total_cost,
                'phases': phases,
                'critical_milestones': [
                    'Design approval',
                    'Material delivery',
                    'System commissioning',
                    'User acceptance'
                ]
            }
            
        except Exception as e:
            logging.error(f"Error generating implementation plan: {str(e)}")
            return None

class WaterQualityAnalyzer:
    """Class for water quality analysis and treatment recommendations"""
    
    def __init__(self):
        self.quality_standards = {
            'ph': {'min': 6.5, 'max': 8.5, 'unit': 'pH units'},
            'tds': {'max': 500, 'unit': 'mg/L'},
            'turbidity': {'max': 5, 'unit': 'NTU'},
            'coliform': {'max': 0, 'unit': 'CFU/100ml'},
            'hardness': {'max': 300, 'unit': 'mg/L as CaCO3'}
        }
    
    def analyze_water_quality(self, test_results):
        """Analyze water quality against standards"""
        try:
            analysis = {}
            
            for parameter, value in test_results.items():
                if parameter in self.quality_standards:
                    standard = self.quality_standards[parameter]
                    
                    compliance = True
                    issues = []
                    
                    if 'min' in standard and value < standard['min']:
                        compliance = False
                        issues.append(f"Below minimum ({standard['min']} {standard['unit']})")
                    
                    if 'max' in standard and value > standard['max']:
                        compliance = False
                        issues.append(f"Above maximum ({standard['max']} {standard['unit']})")
                    
                    analysis[parameter] = {
                        'value': value,
                        'unit': standard['unit'],
                        'compliant': compliance,
                        'issues': issues
                    }
            
            overall_compliance = all(param['compliant'] for param in analysis.values())
            
            return {
                'overall_compliance': overall_compliance,
                'parameter_analysis': analysis,
                'treatment_recommendations': self._get_treatment_recommendations(analysis)
            }
            
        except Exception as e:
            logging.error(f"Error analyzing water quality: {str(e)}")
            return None
    
    def _get_treatment_recommendations(self, analysis):
        """Generate treatment recommendations based on quality issues"""
        recommendations = []
        
        for param, data in analysis.items():
            if not data['compliant']:
                if param == 'ph':
                    if data['value'] < 6.5:
                        recommendations.append("pH adjustment with alkali dosing")
                    else:
                        recommendations.append("pH adjustment with acid dosing")
                
                elif param == 'tds':
                    recommendations.append("Reverse osmosis or distillation")
                
                elif param == 'turbidity':
                    recommendations.append("Enhanced filtration (sand + carbon)")
                
                elif param == 'coliform':
                    recommendations.append("UV disinfection or chlorination")
                
                elif param == 'hardness':
                    recommendations.append("Water softening system")
        
        if not recommendations:
            recommendations.append("Water quality meets standards - basic filtration sufficient")
        
        return recommendations