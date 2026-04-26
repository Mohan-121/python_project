# Fertilizer Recommendations Module
# Provides optimal fertilizer recommendations for different crops
# Including NPK ratios, specific fertilizers, and application methods

FERTILIZER_DATABASE = {
    'rice': {
        'npk_ratio': '120:60:40',
        'nitrogen': {'amount': '120 kg/ha', 'timing': 'Split into 3 applications', 'sources': ['Urea', 'Ammonium Sulfate']},
        'phosphorus': {'amount': '60 kg/ha', 'timing': 'Basal application', 'sources': ['DAP', 'SSP', 'Rock Phosphate']},
        'potassium': {'amount': '40 kg/ha', 'timing': 'Basal application', 'sources': ['MOP', 'Wood Ash']},
        'recommended_fertilizers': [
            {'name': 'DAP (Di-Ammonium Phosphate)', 'dose': '200 kg/ha', 'timing': 'At planting'},
            {'name': 'Urea', 'dose': '50 kg/ha first split', 'timing': 'Tillering stage'},
            {'name': 'Urea', 'dose': '40 kg/ha second split', 'timing': 'Boot stage'},
            {'name': 'Potassium Chloride', 'dose': '40 kg/ha', 'timing': 'Basal application'}
        ],
        'organic_options': ['Compost (5-10 tons/ha)', 'Farm Yard Manure (10-15 tons/ha)', 'Vermicompost (2-3 tons/ha)'],
        'micronutrients': ['Zinc Sulfate: 25 kg/ha', 'Iron Sulfate: 10 kg/ha'],
        'growth_stage_feeding': {
            'vegetative': 'High Nitrogen',
            'reproductive': 'Balanced NPK',
            'maturity': 'Reduce Nitrogen'
        }
    },
    'wheat': {
        'npk_ratio': '100:50:50',
        'nitrogen': {'amount': '100-120 kg/ha', 'timing': 'Split into 2-3 applications', 'sources': ['Urea', 'Ammonium Nitrate']},
        'phosphorus': {'amount': '50-60 kg/ha', 'timing': 'Basal application', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '40-50 kg/ha', 'timing': 'Basal application', 'sources': ['MOP', 'SOP']},
        'recommended_fertilizers': [
            {'name': 'DAP', 'dose': '200 kg/ha', 'timing': 'Sowing/Basal'},
            {'name': 'Urea', 'dose': '50 kg/ha', 'timing': 'Crown root initiation stage (CRI)'},
            {'name': 'Urea', 'dose': '50 kg/ha', 'timing': 'Boot/Flowering stage'},
            {'name': 'MOP/SOP', 'dose': '50 kg/ha', 'timing': 'Basal application'}
        ],
        'organic_options': ['Farm Yard Manure (8-10 tons/ha)', 'Compost (5-8 tons/ha)'],
        'micronutrients': ['Zinc Sulfate: 20 kg/ha', 'Boron: 1 kg/ha'],
        'growth_stage_feeding': {
            'vegetative': 'High Nitrogen',
            'flowering': 'Balanced',
            'grain_filling': 'Potassium boost'
        }
    },
    'chickpea': {
        'npk_ratio': '20:50:40',
        'nitrogen': {'amount': '20-30 kg/ha', 'timing': 'Basal application (limited, as legume)', 'sources': ['Urea only if needed']},
        'phosphorus': {'amount': '50-70 kg/ha', 'timing': 'Basal application', 'sources': ['DAP', 'SSP', 'Rock Phosphate']},
        'potassium': {'amount': '40 kg/ha', 'timing': 'Basal application', 'sources': ['MOP', 'Wood Ash']},
        'recommended_fertilizers': [
            {'name': 'SSP', 'dose': '400-500 kg/ha', 'timing': 'Basal application'},
            {'name': 'MOP', 'dose': '40 kg/ha', 'timing': 'Basal application'},
            {'name': 'Rhizobium inoculated seed', 'dose': 'As per package', 'timing': 'Before sowing'}
        ],
        'organic_options': ['Compost (3-5 tons/ha)', 'Vermicompost (1-2 tons/ha)', 'Biofertilizers with Rhizobium'],
        'micronutrients': ['Zinc Sulfate: 20 kg/ha', 'Boron: 1 kg/ha', 'Molybdenum: 0.5 kg/ha'],
        'growth_stage_feeding': {
            'vegetative': 'Low Nitrogen (relies on Rhizobium)',
            'flowering': 'Phosphorus boost',
            'pod_filling': 'Balanced'
        }
    },
    'maize': {
        'npk_ratio': '120:60:40',
        'nitrogen': {'amount': '120-150 kg/ha', 'timing': 'Split into 2-3 applications', 'sources': ['Urea', 'Ammonium Sulfate']},
        'phosphorus': {'amount': '60 kg/ha', 'timing': 'Basal application', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '40 kg/ha', 'timing': 'Basal application', 'sources': ['MOP']},
        'recommended_fertilizers': [
            {'name': 'DAP', 'dose': '250 kg/ha', 'timing': 'Basal/Sowing'},
            {'name': 'Urea', 'dose': '75 kg/ha', 'timing': '6-leaf stage'},
            {'name': 'Urea', 'dose': '75 kg/ha', 'timing': 'Tasseling stage'},
            {'name': 'MOP', 'dose': '40 kg/ha', 'timing': 'Basal application'}
        ],
        'organic_options': ['Farm Yard Manure (8-10 tons/ha)', 'Vermicompost (3-5 tons/ha)'],
        'micronutrients': ['Zinc Sulfate: 25 kg/ha', 'Iron Sulfate: 10 kg/ha', 'Boron: 1 kg/ha'],
        'growth_stage_feeding': {
            'vegetative': 'High Nitrogen & Potassium',
            'reproductive': 'Balanced NPK',
            'grain_filling': 'High Potassium'
        }
    },
    'pea': {
        'npk_ratio': '20:60:40',
        'nitrogen': {'amount': '20 kg/ha', 'timing': 'Minimal (legume fixation)', 'sources': ['Limited Urea']},
        'phosphorus': {'amount': '60 kg/ha', 'timing': 'Basal application', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '40 kg/ha', 'timing': 'Basal application', 'sources': ['MOP']},
        'recommended_fertilizers': [
            {'name': 'DAP', 'dose': '200-250 kg/ha', 'timing': 'Basal application'},
            {'name': 'MOP', 'dose': '40 kg/ha', 'timing': 'Basal application'},
            {'name': 'Rhizobium inoculation', 'dose': 'As per instructions', 'timing': 'Seed treatment'}
        ],
        'organic_options': ['Compost (3-4 tons/ha)', 'Biofertilizers with Rhizobium'],
        'micronutrients': ['Boron: 1-2 kg/ha', 'Molybdenum: 0.5 kg/ha'],
        'growth_stage_feeding': {
            'vegetative': 'Low Nitrogen',
            'flowering': 'Phosphorus boost',
            'pod_development': 'Balanced'
        }
    },
    'lentil': {
        'npk_ratio': '20:50:30',
        'nitrogen': {'amount': '20 kg/ha', 'timing': 'Minimal', 'sources': ['Rhizobium dependency']},
        'phosphorus': {'amount': '50-60 kg/ha', 'timing': 'Basal application', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '30 kg/ha', 'timing': 'Basal application', 'sources': ['MOP']},
        'recommended_fertilizers': [
            {'name': 'SSP', 'dose': '400 kg/ha', 'timing': 'Basal'},
            {'name': 'MOP', 'dose': '30 kg/ha', 'timing': 'Basal'},
            {'name': 'Rhizobium inoculated seed', 'dose': 'As per package', 'timing': 'Seed treatment'}
        ],
        'organic_options': ['Vermicompost (2-3 tons/ha)', 'Biofertilizers'],
        'micronutrients': ['Boron: 1 kg/ha', 'Zinc: 15 kg/ha'],
        'growth_stage_feeding': {
            'establishment': 'Phosphorus boost',
            'flowering': 'Minimal Nitrogen',
            'pods': 'Balanced'
        }
    },
    'cotton': {
        'npk_ratio': '100:50:50',
        'nitrogen': {'amount': '100-120 kg/ha', 'timing': 'Split applications', 'sources': ['Urea']},
        'phosphorus': {'amount': '50 kg/ha', 'timing': 'Basal', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '50 kg/ha', 'timing': 'Basal + Top dress', 'sources': ['MOP', 'SOP']},
        'recommended_fertilizers': [
            {'name': 'DAP', 'dose': '175 kg/ha', 'timing': 'Basal'},
            {'name': 'Urea', 'dose': '50 kg/ha', 'timing': '45 days after sowing'},
            {'name': 'Urea', 'dose': '50 kg/ha', 'timing': 'At flowering'},
            {'name': 'MOP', 'dose': '50 kg/ha', 'timing': 'Basal'}
        ],
        'organic_options': ['Farm Yard Manure (10 tons/ha)', 'Compost (5-8 tons/ha)'],
        'micronutrients': ['Zinc Sulfate: 25 kg/ha', 'Boron: 1-2 kg/ha', 'Magnesium: 10 kg/ha'],
        'growth_stage_feeding': {
            'vegetative': 'High Nitrogen',
            'flowering': 'Balanced NPK',
            'boll_development': 'High Potassium'
        }
    },
    'sugarcane': {
        'npk_ratio': '180:80:80',
        'nitrogen': {'amount': '180-200 kg/ha', 'timing': 'Split into 3-4 applications', 'sources': ['Urea']},
        'phosphorus': {'amount': '80 kg/ha', 'timing': 'Basal + Split', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '80-100 kg/ha', 'timing': 'Multiple applications', 'sources': ['MOP', 'SOP']},
        'recommended_fertilizers': [
            {'name': 'DAP', 'dose': '250-300 kg/ha', 'timing': 'Basal'},
            {'name': 'Urea', 'dose': '75 kg/ha', 'timing': 'First split (90 DAS)'},
            {'name': 'Urea', 'dose': '75 kg/ha', 'timing': 'Second split (150 DAS)'},
            {'name': 'SOP', 'dose': '100 kg/ha', 'timing': 'Basal + splits'}
        ],
        'organic_options': ['Bagasse compost (10-12 tons/ha)', 'Farm Yard Manure (15 tons/ha)', 'Press Mud (5-10 tons/ha)'],
        'micronutrients': ['Zinc Sulfate: 25 kg/ha', 'Boron: 2-3 kg/ha', 'Iron Sulfate: 10 kg/ha'],
        'growth_stage_feeding': {
            'early_growth': 'High Nitrogen',
            'mid_growth': 'Balanced NPK + Potassium',
            'late_growth': 'High Potassium'
        }
    },
    'soybean': {
        'npk_ratio': '20:50:40',
        'nitrogen': {'amount': '20 kg/ha', 'timing': 'Minimal (Rhizobium fixes N)', 'sources': ['Limited Urea']},
        'phosphorus': {'amount': '50-60 kg/ha', 'timing': 'Basal application', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '40 kg/ha', 'timing': 'Basal application', 'sources': ['MOP']},
        'recommended_fertilizers': [
            {'name': 'DAP', 'dose': '200-250 kg/ha', 'timing': 'Basal'},
            {'name': 'MOP', 'dose': '40 kg/ha', 'timing': 'Basal'},
            {'name': 'Bradyrhizobium inoculation', 'dose': 'As per package', 'timing': 'Seed treatment'}
        ],
        'organic_options': ['Vermicompost (2-3 tons/ha)', 'Biofertilizers with Bradyrhizobium'],
        'micronutrients': ['Molybdenum: 0.5 kg/ha', 'Boron: 1 kg/ha'],
        'growth_stage_feeding': {
            'vegetative': 'Low Nitrogen',
            'flowering': 'Phosphorus + Potassium',
            'pod_fill': 'Balanced'
        }
    },
    'apple': {
        'npk_ratio': '100:50:100',
        'nitrogen': {'amount': '100-150 kg/ha/year', 'timing': 'Spring and early summer', 'sources': ['Urea', 'Ammonium Nitrate']},
        'phosphorus': {'amount': '40-50 kg/ha/year', 'timing': 'Winter and spring', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '100-150 kg/ha/year', 'timing': 'Post-harvest and spring', 'sources': ['SOP', 'MOP']},
        'recommended_fertilizers': [
            {'name': 'Compost/Manure', 'dose': '20-25 tons/ha', 'timing': 'Annual application'},
            {'name': 'NPK (12:32:16)', 'dose': '500 kg/ha', 'timing': 'Spring'},
            {'name': 'SOP', 'dose': '100 kg/ha', 'timing': 'Post-harvest'},
            {'name': 'Foliar spray (DAP)', 'dose': '20 liters/ha', 'timing': 'Flowering'}
        ],
        'organic_options': ['Fully Organic: Compost, Vermicompost, Bio-fertilizers'],
        'micronutrients': ['Zinc: 4-5 kg/ha', 'Boron: 1-2 kg/ha', 'Iron: 5 kg/ha', 'Manganese: 2-3 kg/ha'],
        'growth_stage_feeding': {
            'pre_flowering': 'High Nitrogen',
            'flowering': 'Balanced + Boron',
            'fruit_development': 'High Potassium'
        }
    },
    'banana': {
        'npk_ratio': '100:60:100',
        'nitrogen': {'amount': '100-150 kg/ha/year', 'timing': 'Frequent splits', 'sources': ['Urea']},
        'phosphorus': {'amount': '50-60 kg/ha/year', 'timing': 'Basal + splits', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '100-150 kg/ha/year', 'timing': 'Frequent splits', 'sources': ['MOP', 'SOP']},
        'recommended_fertilizers': [
            {'name': 'Compost/FYM', 'dose': '25-30 tons/ha/year', 'timing': 'Throughout year'},
            {'name': 'NPK (10:30:40)', 'dose': '300-400 kg/ha/year', 'timing': 'In splits'},
            {'name': 'SOP foliar', 'dose': '20 liters/ha', 'timing': '3-4 times/year'},
            {'name': 'Micronutrient mix', 'dose': 'Monthly', 'timing': 'Foliar spray'}
        ],
        'organic_options': ['Vermicompost (10-15 tons/ha/year)', 'Neem cake (2 tons/ha)', 'Bio-fertilizers'],
        'micronutrients': ['Boron: 2-3 kg/ha', 'Zinc: 3-5 kg/ha', 'Magnesium: 10 kg/ha'],
        'growth_stage_feeding': {
            'establishment': 'High Nitrogen',
            'flowering': 'Balanced',
            'fruit_development': 'High Potassium'
        }
    },
    'orange': {
        'npk_ratio': '100:40:100',
        'nitrogen': {'amount': '100-150 kg/ha/year', 'timing': 'Spring and post-harvest', 'sources': ['Urea']},
        'phosphorus': {'amount': '40-50 kg/ha/year', 'timing': 'Winter', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '80-100 kg/ha/year', 'timing': 'Post-harvest', 'sources': ['SOP', 'MOP']},
        'recommended_fertilizers': [
            {'name': 'FYM/Compost', 'dose': '20-25 tons/ha', 'timing': 'Annual'},
            {'name': 'NPK (10:30:40)', 'dose': '300-400 kg/ha', 'timing': 'In splits'},
            {'name': 'SOP', 'dose': '100 kg/ha', 'timing': 'Post-harvest'},
            {'name': 'Foliar spray', 'dose': '20 liters/ha (DAP)', 'timing': 'Monthly during season'}
        ],
        'organic_options': ['Vermicompost (5-8 tons/ha)', 'Biofertilizers', 'Neem cake'],
        'micronutrients': ['Zinc: 5 kg/ha', 'Boron: 1-2 kg/ha', 'Iron: 5 kg/ha', 'Manganese: 2-3 kg/ha'],
        'growth_stage_feeding': {
            'pre_bloom': 'Nitrogen boost',
            'flowering': 'Boron (foliar)',
            'fruit_development': 'High Potassium'
        }
    },
    'papaya': {
        'npk_ratio': '100:50:100',
        'nitrogen': {'amount': '100-120 kg/ha/year', 'timing': 'Monthly', 'sources': ['Urea']},
        'phosphorus': {'amount': '50 kg/ha/year', 'timing': 'Monthly', 'sources': ['SSP', 'DAP']},
        'potassium': {'amount': '100-150 kg/ha/year', 'timing': 'Monthly', 'sources': ['SOP', 'MOP']},
        'recommended_fertilizers': [
            {'name': 'FYM', 'dose': '20-25 tons/ha', 'timing': 'At planting'},
            {'name': 'NPK (6:24:24)', 'dose': '150 kg/quarter', 'timing': '4 times/year'},
            {'name': 'Micronutrient mix', 'dose': 'Monthly', 'timing': 'Foliar spray'}
        ],
        'organic_options': ['Vermicompost (10 tons/ha/year)', 'Biofertilizers'],
        'micronutrients': ['Boron: 1-2 kg/ha', 'Zinc: 3-5 kg/ha', 'Magnesium: 5-10 kg/ha'],
        'growth_stage_feeding': {
            'vegetative': 'High Nitrogen',
            'flowering': 'Balanced',
            'fruiting': 'High Potassium'
        }
    },
    'coconut': {
        'npk_ratio': '80:40:80',
        'nitrogen': {'amount': '80-100 kg/ha/year', 'timing': 'Two splits', 'sources': ['Urea']},
        'phosphorus': {'amount': '40 kg/ha/year', 'timing': 'Basal', 'sources': ['SSP', 'Rock Phosphate']},
        'potassium': {'amount': '80-100 kg/ha/year', 'timing': 'Two splits', 'sources': ['MOP', 'Wood ash']},
        'recommended_fertilizers': [
            {'name': 'FYM/Compost', 'dose': '15-20 tons/ha', 'timing': 'Annual'},
            {'name': 'Urea', 'dose': '50 kg/ha', 'timing': 'March-April'},
            {'name': 'Urea', 'dose': '50 kg/ha', 'timing': 'September-October'},
            {'name': 'MOP', 'dose': '100 kg/ha', 'timing': 'Split (June & December)'}
        ],
        'organic_options': ['Coir pith compost', 'Biofertilizers', 'Azospirillum and Azotobacter'],
        'micronutrients': ['Boron: 1-2 kg/ha', 'Manganese: 10-15 kg/ha', 'Copper: 1-2 kg/ha'],
        'growth_stage_feeding': {
            'early': 'High Nitrogen',
            'production': 'Balanced NPK',
            'high_yield': 'Extra Potassium'
        }
    },
    'pomegranate': {
        'npk_ratio': '80:40:80',
        'nitrogen': {'amount': '80-120 kg/ha/year', 'timing': 'Spring and summer', 'sources': ['Urea']},
        'phosphorus': {'amount': '40-50 kg/ha/year', 'timing': 'Basal', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '80 kg/ha/year', 'timing': 'Post-harvest', 'sources': ['SOP', 'MOP']},
        'recommended_fertilizers': [
            {'name': 'FYM/Compost', 'dose': '20-25 tons/ha', 'timing': 'Annual'},
            {'name': 'NPK (8:24:24)', 'dose': '200-250 kg/ha', 'timing': 'Spring'},
            {'name': 'SOP', 'dose': '80 kg/ha', 'timing': 'Post-harvest'}
        ],
        'organic_options': ['Vermicompost (5-8 tons/ha)', 'Biofertilizers'],
        'micronutrients': ['Zinc: 3-5 kg/ha', 'Boron: 1-2 kg/ha', 'Iron: 5 kg/ha'],
        'growth_stage_feeding': {
            'pre_bloom': 'Nitrogen boost',
            'flowering': 'Boron spray',
            'fruit_development': 'High Potassium'
        }
    },
    'jute': {
        'npk_ratio': '80:40:40',
        'nitrogen': {'amount': '80-100 kg/ha', 'timing': 'Two splits', 'sources': ['Urea']},
        'phosphorus': {'amount': '40 kg/ha', 'timing': 'Basal', 'sources': ['SSP', 'DAP']},
        'potassium': {'amount': '40 kg/ha', 'timing': 'Basal', 'sources': ['MOP']},
        'recommended_fertilizers': [
            {'name': 'DAP', 'dose': '150 kg/ha', 'timing': 'Basal'},
            {'name': 'Urea', 'dose': '50 kg/ha', 'timing': 'At sowing'},
            {'name': 'Urea', 'dose': '50 kg/ha', 'timing': 'At first weeding'},
            {'name': 'MOP', 'dose': '40 kg/ha', 'timing': 'Basal'}
        ],
        'organic_options': ['Farm Yard Manure (5-10 tons/ha)', 'Compost (3-5 tons/ha)'],
        'micronutrients': ['Boron: 1 kg/ha'],
        'growth_stage_feeding': {
            'early': 'Nitrogen and Phosphorus',
            'fiber_development': 'Balanced',
            'maturity': 'Potassium'
        }
    },
    'kidneybeans': {
        'npk_ratio': '20:50:40',
        'nitrogen': {'amount': '20-30 kg/ha', 'timing': 'Minimal', 'sources': ['Rhizobium inoculation']},
        'phosphorus': {'amount': '50-60 kg/ha', 'timing': 'Basal', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '40 kg/ha', 'timing': 'Basal', 'sources': ['MOP']},
        'recommended_fertilizers': [
            {'name': 'SSP', 'dose': '300-350 kg/ha', 'timing': 'Basal'},
            {'name': 'MOP', 'dose': '40 kg/ha', 'timing': 'Basal'},
            {'name': 'Rhizobium inoculation', 'dose': 'As per package', 'timing': 'Seed treatment'}
        ],
        'organic_options': ['Vermicompost (2-3 tons/ha)', 'Biofertilizers'],
        'micronutrients': ['Boron: 1 kg/ha', 'Molybdenum: 0.5 kg/ha'],
        'growth_stage_feeding': {
            'early': 'Phosphorus boost',
            'flowering': 'Balanced',
            'pod_fill': 'Potassium'
        }
    },
    'mothbeans': {
        'npk_ratio': '20:50:40',
        'nitrogen': {'amount': '20 kg/ha', 'timing': 'Minimal (Rhizobium)', 'sources': ['Limited']},
        'phosphorus': {'amount': '50 kg/ha', 'timing': 'Basal', 'sources': ['SSP']},
        'potassium': {'amount': '40 kg/ha', 'timing': 'Basal', 'sources': ['MOP']},
        'recommended_fertilizers': [
            {'name': 'SSP', 'dose': '300 kg/ha', 'timing': 'Basal'},
            {'name': 'MOP', 'dose': '40 kg/ha', 'timing': 'Basal'},
            {'name': 'Rhizobium culture', 'dose': 'As per package', 'timing': 'Seed treatment'}
        ],
        'organic_options': ['Biofertilizers with Rhizobium', 'Vermicompost (1-2 tons/ha)'],
        'micronutrients': ['Boron: 1 kg/ha'],
        'growth_stage_feeding': {
            'early': 'Phosphorus',
            'flowering': 'Balanced',
            'maturity': 'Potassium'
        }
    },
    'mungbean': {
        'npk_ratio': '20:50:30',
        'nitrogen': {'amount': '20 kg/ha', 'timing': 'Minimal', 'sources': ['Rhizobium']},
        'phosphorus': {'amount': '50 kg/ha', 'timing': 'Basal', 'sources': ['SSP', 'DAP']},
        'potassium': {'amount': '30 kg/ha', 'timing': 'Basal', 'sources': ['MOP']},
        'recommended_fertilizers': [
            {'name': 'DAP', 'dose': '200 kg/ha', 'timing': 'Basal'},
            {'name': 'MOP', 'dose': '30 kg/ha', 'timing': 'Basal'},
            {'name': 'Rhizobium inoculation', 'dose': 'As per package', 'timing': 'Seed'},
            {'name': 'Foliar Micronutrient', 'dose': '2 applications', 'timing': 'Vegetative & flowering'}
        ],
        'organic_options': ['Vermicompost (1-2 tons/ha)', 'Biofertilizers'],
        'micronutrients': ['Zinc: 10 kg/ha', 'Boron: 1 kg/ha', 'Molybdenum: 0.3 kg/ha'],
        'growth_stage_feeding': {
            'early': 'Phosphorus',
            'flowering': 'Micronutrients',
            'pod_fill': 'Balanced'
        }
    },
    'muskmelon': {
        'npk_ratio': '60:50:50',
        'nitrogen': {'amount': '60 kg/ha', 'timing': 'Splits at stages', 'sources': ['Urea']},
        'phosphorus': {'amount': '50 kg/ha', 'timing': 'Basal', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '50 kg/ha', 'timing': 'Basal + splits', 'sources': ['MOP']},
        'recommended_fertilizers': [
            {'name': 'DAP', 'dose': '200 kg/ha', 'timing': 'Basal'},
            {'name': 'Urea', 'dose': '30 kg/ha', 'timing': 'At flowering'},
            {'name': 'MOP', 'dose': '50 kg/ha', 'timing': 'Basal'},
            {'name': 'Magnesium Sulfate', 'dose': '10 kg/ha', 'timing': 'At fruit set'}
        ],
        'organic_options': ['Compost (5-8 tons/ha)', 'Vermicompost (2-3 tons/ha)'],
        'micronutrients': ['Boron: 2 kg/ha', 'Zinc: 5 kg/ha'],
        'growth_stage_feeding': {
            'vegetative': 'High Nitrogen',
            'flowering': 'Phosphorus + Boron',
            'fruit_development': 'Potassium'
        }
    },
    'pigeonpea': {
        'npk_ratio': '20:50:40',
        'nitrogen': {'amount': '20 kg/ha', 'timing': 'Minimal', 'sources': ['Rhizobium']},
        'phosphorus': {'amount': '50-60 kg/ha', 'timing': 'Basal', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '40 kg/ha', 'timing': 'Basal', 'sources': ['MOP']},
        'recommended_fertilizers': [
            {'name': 'DAP', 'dose': '200 kg/ha', 'timing': 'Basal'},
            {'name': 'MOP', 'dose': '40 kg/ha', 'timing': 'Basal'},
            {'name': 'Rhizobium + PSB culture', 'dose': 'As per package', 'timing': 'Seed treatment'}
        ],
        'organic_options': ['Vermicompost (2-3 tons/ha)', 'Biofertilizers'],
        'micronutrients': ['Boron: 1 kg/ha', 'Molybdenum: 0.5 kg/ha'],
        'growth_stage_feeding': {
            'early': 'Phosphorus',
            'flowering': 'Balanced',
            'pod_fill': 'Potassium'
        }
    },
    'watermelon': {
        'npk_ratio': '60:50:50',
        'nitrogen': {'amount': '60 kg/ha', 'timing': 'Split at stages', 'sources': ['Urea']},
        'phosphorus': {'amount': '50 kg/ha', 'timing': 'Basal', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '50-60 kg/ha', 'timing': 'Basal + splits', 'sources': ['MOP', 'SOP']},
        'recommended_fertilizers': [
            {'name': 'DAP', 'dose': '200-250 kg/ha', 'timing': 'Basal'},
            {'name': 'Urea', 'dose': '30 kg/ha', 'timing': 'At flowering'},
            {'name': 'SOP', 'dose': '60 kg/ha', 'timing': 'Basal'},
            {'name': 'Calcium Nitrate', 'dose': '10 kg/ha', 'timing': 'At fruit set'}
        ],
        'organic_options': ['Cow dung compost (8-10 tons/ha)', 'Vermicompost (3-5 tons/ha)'],
        'micronutrients': ['Boron: 2-3 kg/ha', 'Zinc: 5 kg/ha', 'Calcium: 10 kg/ha'],
        'growth_stage_feeding': {
            'vegetative': 'High Nitrogen',
            'flowering': 'Phosphorus + Boron',
            'fruit_development': 'High Potassium'
        }
    },
    'blackgram': {
        'npk_ratio': '20:40:20',
        'nitrogen': {'amount': '20 kg/ha', 'timing': 'Basal application', 'sources': ['Urea (limited)']},
        'phosphorus': {'amount': '40 kg/ha', 'timing': 'Basal application', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '20 kg/ha', 'timing': 'Basal application', 'sources': ['MOP']},
        'recommended_fertilizers': [
            {'name': 'SSP', 'dose': '200 kg/ha', 'timing': 'Basal application'},
            {'name': 'Urea', 'dose': '10 kg/ha', 'timing': 'At flowering'}
        ],
        'organic_options': ['Farm Yard Manure (5 tons/ha)', 'Compost (3 tons/ha)'],
        'micronutrients': ['Molybdenum: 0.5 kg/ha', 'Zinc: 5 kg/ha'],
        'growth_stage_feeding': {
            'vegetative': 'Low Nitrogen',
            'flowering': 'Phosphorus boost',
            'pod_filling': 'Balanced'
        }
    },
    'coffee': {
        'npk_ratio': '100:40:120',
        'nitrogen': {'amount': '100 kg/ha', 'timing': 'Split applications', 'sources': ['Urea', 'Ammonium Sulfate']},
        'phosphorus': {'amount': '40 kg/ha', 'timing': 'Basal application', 'sources': ['Rock Phosphate', 'SSP']},
        'potassium': {'amount': '120 kg/ha', 'timing': 'Split applications', 'sources': ['MOP', 'Wood Ash']},
        'recommended_fertilizers': [
            {'name': 'Urea', 'dose': '50 kg/ha', 'timing': 'March and September'},
            {'name': 'Rock Phosphate', 'dose': '200 kg/ha', 'timing': 'Basal'},
            {'name': 'MOP', 'dose': '60 kg/ha', 'timing': 'March and September'}
        ],
        'organic_options': ['Coffee pulp compost', 'Green manure', 'Vermicompost'],
        'micronutrients': ['Zinc: 5 kg/ha', 'Boron: 1 kg/ha', 'Magnesium: 10 kg/ha'],
        'growth_stage_feeding': {
            'vegetative': 'Balanced NPK',
            'flowering': 'High Potassium',
            'berry_development': 'High Nitrogen'
        }
    },
    'grapes': {
        'npk_ratio': '60:30:80',
        'nitrogen': {'amount': '60 kg/ha', 'timing': 'Split applications', 'sources': ['Urea', 'Ammonium Nitrate']},
        'phosphorus': {'amount': '30 kg/ha', 'timing': 'Basal application', 'sources': ['SSP', 'DAP']},
        'potassium': {'amount': '80 kg/ha', 'timing': 'Split applications', 'sources': ['MOP', 'SOP']},
        'recommended_fertilizers': [
            {'name': 'Urea', 'dose': '30 kg/ha', 'timing': 'Bud break and after harvest'},
            {'name': 'SSP', 'dose': '150 kg/ha', 'timing': 'Basal'},
            {'name': 'MOP', 'dose': '40 kg/ha', 'timing': 'Bud break and veraison'}
        ],
        'organic_options': ['Farm Yard Manure (10 tons/ha)', 'Compost (5 tons/ha)'],
        'micronutrients': ['Zinc: 5 kg/ha', 'Boron: 2 kg/ha', 'Iron: 5 kg/ha'],
        'growth_stage_feeding': {
            'bud_break': 'High Nitrogen',
            'flowering': 'Balanced',
            'fruit_development': 'High Potassium'
        }
    },
    'mango': {
        'npk_ratio': '100:50:100',
        'nitrogen': {'amount': '100 kg/ha', 'timing': 'Split applications', 'sources': ['Urea', 'Ammonium Sulfate']},
        'phosphorus': {'amount': '50 kg/ha', 'timing': 'Basal application', 'sources': ['SSP', 'Rock Phosphate']},
        'potassium': {'amount': '100 kg/ha', 'timing': 'Split applications', 'sources': ['MOP', 'Wood Ash']},
        'recommended_fertilizers': [
            {'name': 'Urea', 'dose': '50 kg/ha', 'timing': 'February and July'},
            {'name': 'SSP', 'dose': '250 kg/ha', 'timing': 'Basal'},
            {'name': 'MOP', 'dose': '50 kg/ha', 'timing': 'February and July'}
        ],
        'organic_options': ['Farm Yard Manure (20 tons/ha)', 'Compost (10 tons/ha)', 'Green manure'],
        'micronutrients': ['Zinc: 5 kg/ha', 'Boron: 2 kg/ha', 'Manganese: 2 kg/ha'],
        'growth_stage_feeding': {
            'vegetative': 'High Nitrogen',
            'flowering': 'Balanced NPK',
            'fruit_development': 'High Potassium'
        }
    },
    'pigeonpeas': {
        'npk_ratio': '20:40:20',
        'nitrogen': {'amount': '20 kg/ha', 'timing': 'Basal application', 'sources': ['Urea (limited)']},
        'phosphorus': {'amount': '40 kg/ha', 'timing': 'Basal application', 'sources': ['DAP', 'SSP']},
        'potassium': {'amount': '20 kg/ha', 'timing': 'Basal application', 'sources': ['MOP']},
        'recommended_fertilizers': [
            {'name': 'SSP', 'dose': '200 kg/ha', 'timing': 'Basal application'},
            {'name': 'Urea', 'dose': '10 kg/ha', 'timing': 'At flowering'}
        ],
        'organic_options': ['Farm Yard Manure (5 tons/ha)', 'Compost (3 tons/ha)'],
        'micronutrients': ['Molybdenum: 0.5 kg/ha', 'Zinc: 5 kg/ha'],
        'growth_stage_feeding': {
            'vegetative': 'Low Nitrogen',
            'flowering': 'Phosphorus boost',
            'pod_filling': 'Balanced'
        }
    }
}

def get_fertilizer_recommendations(crop_name):
    """
    Get comprehensive fertilizer recommendations for a specific crop.
    
    Args:
        crop_name: Name of the crop (should be lowercase)
    
    Returns:
        Dictionary with fertilizer recommendations or error message
    """
    crop_lower = crop_name.lower()
    
    if crop_lower not in FERTILIZER_DATABASE:
        return {
            'error': f'Fertilizer recommendations not available for {crop_name}',
            'message': 'Please contact agricultural extension for custom recommendations'
        }
    
    recommendations = FERTILIZER_DATABASE[crop_lower].copy()
    recommendations['crop'] = crop_name
    
    return recommendations

def get_npk_ratio(crop_name):
    """Get NPK ratio for a crop"""
    crop_lower = crop_name.lower()
    if crop_lower in FERTILIZER_DATABASE:
        return FERTILIZER_DATABASE[crop_lower].get('npk_ratio', 'Not available')
    return 'Not available'

def get_recommended_fertilizers(crop_name):
    """Get list of recommended fertilizer products"""
    crop_lower = crop_name.lower()
    if crop_lower in FERTILIZER_DATABASE:
        return FERTILIZER_DATABASE[crop_lower].get('recommended_fertilizers', [])
    return []

def get_organic_options(crop_name):
    """Get organic fertilizer alternatives"""
    crop_lower = crop_name.lower()
    if crop_lower in FERTILIZER_DATABASE:
        return FERTILIZER_DATABASE[crop_lower].get('organic_options', [])
    return []

def get_micronutrients(crop_name):
    """Get micronutrient recommendations"""
    crop_lower = crop_name.lower()
    if crop_lower in FERTILIZER_DATABASE:
        return FERTILIZER_DATABASE[crop_lower].get('micronutrients', [])
    return []

# Example usage
if __name__ == '__main__':
    print("=== Fertilizer Recommendations Test ===\n")
    
    # Test 1: Get recommendations for rice
    rice_fert = get_fertilizer_recommendations('rice')
    print(f"Crop: {rice_fert.get('crop', 'N/A')}")
    print(f"NPK Ratio: {rice_fert.get('npk_ratio', 'N/A')}")
    print(f"Recommended Fertilizers:")
    for fert in rice_fert.get('recommended_fertilizers', [])[:2]:
        print(f"  - {fert['name']}: {fert['dose']} ({fert['timing']})")
    print(f"Organic Options: {rice_fert.get('organic_options', [])[:1]}")
    print(f"Micronutrients: {rice_fert.get('micronutrients', [])[:1]}\n")
    
    # Test 2: Get recommendations for wheat
    wheat_fert = get_fertilizer_recommendations('wheat')
    print(f"Crop: {wheat_fert.get('crop', 'N/A')}")
    print(f"NPK Ratio: {wheat_fert.get('npk_ratio', 'N/A')}")
    
    # Test 3: Invalid crop
    invalid = get_fertilizer_recommendations('invalid_crop')
    print(f"Invalid crop test: {invalid.get('error', 'Success')}")
