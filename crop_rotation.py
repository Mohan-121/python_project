# Crop Rotation Pattern Module
# Defines sustainable crop rotation practices based on crop families
# Helps prevent soil depletion and disease buildup

# Crop rotation patterns and seasonal suitability
CROP_ROTATION_PATTERNS = {
    # Legumes (Nitrogen-fixing) - good for rotating before heavy feeders
    'chickpea': {
        'family': 'legume',
        'next_crops': ['wheat', 'rice', 'maize', 'sugarcane', 'cotton'],
        'avoid_after': ['chickpea', 'pea'],
        'current_season': 'winter',
        'next_season': 'summer'
    },
    'pea': {
        'family': 'legume',
        'next_crops': ['wheat', 'rice', 'maize', 'sugarcane'],
        'avoid_after': ['chickpea', 'pea'],
        'current_season': 'winter',
        'next_season': 'summer'
    },
    
    # Cereals (Heavy feeders)
    'rice': {
        'family': 'cereal',
        'next_crops': ['chickpea', 'pea', 'lentil', 'wheat'],
        'avoid_after': ['rice', 'maize', 'sugarcane'],
        'current_season': 'kharif',
        'next_season': 'rabi'
    },
    'wheat': {
        'family': 'cereal',
        'next_crops': ['chickpea', 'pea', 'lentil', 'maize'],
        'avoid_after': ['wheat', 'rice', 'maize'],
        'current_season': 'rabi',
        'next_season': 'kharif'
    },
    'maize': {
        'family': 'cereal',
        'next_crops': ['chickpea', 'pea', 'lentil', 'soybean'],
        'avoid_after': ['rice', 'maize', 'sugarcane'],
        'current_season': 'kharif',
        'next_season': 'rabi'
    },
    
    # Pulses
    'lentil': {
        'family': 'pulse',
        'next_crops': ['wheat', 'rice', 'maize', 'sugarcane'],
        'avoid_after': ['lentil', 'chickpea', 'pea'],
        'current_season': 'rabi',
        'next_season': 'kharif'
    },
    
    # Cash Crops
    'sugarcane': {
        'family': 'cash_crop',
        'next_crops': ['chickpea', 'lentil', 'pea', 'wheat'],
        'avoid_after': ['sugarcane', 'cotton'],
        'current_season': 'year_round',
        'next_season': 'year_round'
    },
    'cotton': {
        'family': 'cash_crop',
        'next_crops': ['chickpea', 'lentil', 'pea', 'wheat'],
        'avoid_after': ['cotton', 'sugarcane'],
        'current_season': 'kharif',
        'next_season': 'rabi'
    },
    
    # Oilseeds
    'soybean': {
        'family': 'oilseed',
        'next_crops': ['wheat', 'rice', 'maize', 'sugarcane'],
        'avoid_after': ['soybean'],
        'current_season': 'kharif',
        'next_season': 'rabi'
    },
    
    # Vegetables/Tubers
    'apple': {
        'family': 'fruit',
        'next_crops': [],
        'avoid_after': [],
        'current_season': 'year_round',
        'next_season': 'year_round'
    },
    'banana': {
        'family': 'fruit',
        'next_crops': [],
        'avoid_after': [],
        'current_season': 'year_round',
        'next_season': 'year_round'
    },
    'papaya': {
        'family': 'fruit',
        'next_crops': [],
        'avoid_after': [],
        'current_season': 'year_round',
        'next_season': 'year_round'
    },
    'coconut': {
        'family': 'fruit',
        'next_crops': [],
        'avoid_after': [],
        'current_season': 'year_round',
        'next_season': 'year_round'
    },
    'orange': {
        'family': 'fruit',
        'next_crops': [],
        'avoid_after': [],
        'current_season': 'year_round',
        'next_season': 'year_round'
    },
    'jute': {
        'family': 'fiber',
        'next_crops': ['rice', 'wheat', 'lentil'],
        'avoid_after': ['jute'],
        'current_season': 'kharif',
        'next_season': 'rabi'
    },
    'kidneybeans': {
        'family': 'legume',
        'next_crops': ['wheat', 'rice', 'maize'],
        'avoid_after': ['kidneybeans', 'mothbeans', 'pea', 'chickpea'],
        'current_season': 'kharif',
        'next_season': 'rabi'
    },
    'mothbeans': {
        'family': 'legume',
        'next_crops': ['wheat', 'maize', 'sugarcane'],
        'avoid_after': ['mothbeans', 'kidneybeans', 'pea'],
        'current_season': 'kharif',
        'next_season': 'rabi'
    },
    'mungbean': {
        'family': 'legume',
        'next_crops': ['wheat', 'rice', 'sugarcane'],
        'avoid_after': ['mungbean'],
        'current_season': 'summer',
        'next_season': 'kharif'
    },
    'muskmelon': {
        'family': 'vegetable',
        'next_crops': ['wheat', 'lentil'],
        'avoid_after': ['muskmelon'],
        'current_season': 'summer',
        'next_season': 'winter'
    },
    'pigeonpea': {
        'family': 'legume',
        'next_crops': ['wheat', 'rice', 'maize'],
        'avoid_after': ['pigeonpea'],
        'current_season': 'kharif',
        'next_season': 'rabi'
    },
    'pomegranate': {
        'family': 'fruit',
        'next_crops': [],
        'avoid_after': [],
        'current_season': 'year_round',
        'next_season': 'year_round'
    },
    'watermelon': {
        'family': 'vegetable',
        'next_crops': ['wheat', 'lentil'],
        'avoid_after': ['watermelon', 'muskmelon'],
        'current_season': 'summer',
        'next_season': 'winter'
    },
    'blackgram': {
        'family': 'legume',
        'next_crops': ['wheat', 'rice', 'maize', 'sugarcane'],
        'avoid_after': ['blackgram', 'chickpea', 'pea'],
        'current_season': 'kharif',
        'next_season': 'rabi'
    },
    'coffee': {
        'family': 'beverage',
        'next_crops': [],
        'avoid_after': [],
        'current_season': 'year_round',
        'next_season': 'year_round'
    },
    'grapes': {
        'family': 'fruit',
        'next_crops': [],
        'avoid_after': [],
        'current_season': 'year_round',
        'next_season': 'year_round'
    },
    'mango': {
        'family': 'fruit',
        'next_crops': [],
        'avoid_after': [],
        'current_season': 'year_round',
        'next_season': 'year_round'
    },
    'pigeonpeas': {
        'family': 'legume',
        'next_crops': ['wheat', 'rice', 'maize'],
        'avoid_after': ['pigeonpeas'],
        'current_season': 'kharif',
        'next_season': 'rabi'
    }
}

# Season mapping to help with seasonal recommendations
SEASON_CROPS = {
    'kharif': ['rice', 'maize', 'cotton', 'soybean', 'jute', 'kidneybeans', 
               'mothbeans', 'pigeonpea', 'mungbean'],
    'rabi': ['wheat', 'chickpea', 'pea', 'lentil', 'muskmelon', 'watermelon'],
    'summer': ['muskmelon', 'watermelon', 'mungbean'],
    'year_round': ['apple', 'banana', 'papaya', 'coconut', 'orange', 'pomegranate', 'sugarcane']
}

def get_rotation_recommendations(previous_crop, current_season=None):
    """
    Get recommended crops based on previous crop (crop rotation best practice).
    
    Args:
        previous_crop: The crop grown in the previous season
        current_season: Current season (kharif/rabi/summer/year_round)
    
    Returns:
        dict with rotation recommendations and seasonal info
    """
    previous_crop_lower = previous_crop.lower()
    
    if previous_crop_lower not in CROP_ROTATION_PATTERNS:
        return {'error': f'Crop {previous_crop} not found in rotation database'}
    
    crop_info = CROP_ROTATION_PATTERNS[previous_crop_lower]
    next_crops = crop_info.get('next_crops', [])
    avoid_crops = crop_info.get('avoid_after', [])
    
    recommendations = {
        'previous_crop': previous_crop,
        'previous_family': crop_info.get('family'),
        'recommended_for_rotation': next_crops,
        'should_avoid': avoid_crops,
        'season_info': {
            'previous_season': crop_info.get('current_season'),
            'following_season': crop_info.get('next_season')
        }
    }
    
    return recommendations

def get_seasonal_crops(season):
    """
    Get all crops suitable for a specific season.
    
    Args:
        season: 'kharif', 'rabi', 'summer', or 'year_round'
    
    Returns:
        List of crops suitable for that season
    """
    return SEASON_CROPS.get(season, [])

def get_current_and_next_season_crops(current_season):
    """
    Get crops suitable for current season and next season.
    
    Args:
        current_season: Current season
    
    Returns:
        dict with current and next season crops
    """
    season_order = ['kharif', 'rabi', 'summer', 'kharif']  # cycle
    
    try:
        current_idx = season_order.index(current_season)
        next_season = season_order[current_idx + 1] if current_idx < len(season_order) - 1 else season_order[0]
    except ValueError:
        return {'error': f'Invalid season: {current_season}'}
    
    return {
        'current_season': current_season,
        'current_crops': SEASON_CROPS.get(current_season, []),
        'next_season': next_season,
        'next_season_crops': SEASON_CROPS.get(next_season, [])
    }

def rank_rotational_recommendations(previous_crop, ml_top_crops, current_season=None):
    """
    Rank ML predictions based on crop rotation best practices.
    
    Args:
        previous_crop: The crop grown previously
        ml_top_crops: List of top crops from ML model (sorted by probability)
        current_season: Current season
    
    Returns:
        Ranked crops with rotation-adjusted scores
    """
    rotation_info = get_rotation_recommendations(previous_crop, current_season)
    
    if 'error' in rotation_info:
        return None
    
    recommended = rotation_info['recommended_for_rotation']
    ranked_crops = []
    
    for crop in ml_top_crops:
        crop_lower = crop.lower() if isinstance(crop, str) else str(crop).lower()
        
        if crop_lower in [r.lower() for r in recommended]:
            # Good rotation candidate - boost score
            priority = 'excellent_rotation_match'
            boost = 10
        elif crop_lower in [a.lower() for a in rotation_info['should_avoid']]:
            # Poor rotation candidate - lower score
            priority = 'poor_rotation_match'
            boost = -10
        else:
            # Neutral rotation
            priority = 'neutral_rotation'
            boost = 0
        
        ranked_crops.append({
            'crop': crop,
            'rotation_priority': priority,
            'rotation_boost': boost
        })
    
    return ranked_crops

# Example usage
if __name__ == '__main__':
    # Test crop rotation recommendations
    print("=== Crop Rotation Test ===")
    
    # Test 1: Get recommendations after rice
    rotation = get_rotation_recommendations('rice', 'kharif')
    print(f"\nAfter growing rice:")
    print(f"  Recommended next crops: {rotation['recommended_for_rotation']}")
    print(f"  Crops to avoid: {rotation['should_avoid']}")
    
    # Test 2: Get seasonal crops
    print(f"\nKharif season crops: {get_seasonal_crops('kharif')}")
    print(f"Rabi season crops: {get_seasonal_crops('rabi')}")
    
    # Test 3: Get current and next season crops
    seasonal_info = get_current_and_next_season_crops('kharif')
    print(f"\nCurrent (Kharif) crops: {seasonal_info['current_crops']}")
    print(f"Next (Rabi) crops: {seasonal_info['next_season_crops']}")
