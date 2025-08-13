#!/usr/bin/env python3
"""
Complete Itinerary-to-Airbnb Workflow for Claude Code

USAGE:
1. Paste your itinerary text into the ITINERARY_TEXT variable below
2. Run: process_itinerary_and_search()
3. Get your formatted results in airbnb_itinerary_results.txt

This workflow will:
- Parse your itinerary intelligently
- Extract locations and dates
- Search Airbnb using MCP
- Generate formatted results with 5 high-end + 5 mid-range options per location
"""

import re
from datetime import datetime, timedelta
from typing import List, Dict, Any, Tuple, Optional

# =============================================================================
# PASTE YOUR ITINERARY HERE
# =============================================================================

ITINERARY_TEXT = """
EUROWINTER 2026 TRIP ITINERARY
==============================

Family: 2 adults + 3 children (ages 13, 9, and 4)
Trip Duration: December 23, 2024 - January 16, 2025

LOCATIONS AND DATES:

1. Den Haag/Kijkduin Beach Area, Netherlands
   Dates: December 23, 2024 - January 3, 2025
   Duration: 11 nights
   Activities: Beach, Vogelwijk area exploration

2. Grindelwald, Switzerland  
   Dates: January 11, 2025 - January 14, 2025
   Duration: 3 nights
   Activities: Skiing, mountain views, winter sports

3. Lucerne, Switzerland
   Dates: January 14, 2025 - January 16, 2025
   Duration: 2 nights
   Activities: Lake views, city exploration, departure preparation
"""

# =============================================================================
# FAMILY CONFIGURATION
# =============================================================================

FAMILY_CONFIG = {
    'adults': 2,
    'children': 3,
    'children_ages': [13, 9, 4]
}

# =============================================================================
# INTELLIGENT ITINERARY PARSER
# =============================================================================

class SmartItineraryParser:
    def __init__(self):
        # Comprehensive month mappings
        self.months = {
            # English full names
            'january': 1, 'february': 2, 'march': 3, 'april': 4,
            'may': 5, 'june': 6, 'july': 7, 'august': 8,
            'september': 9, 'october': 10, 'november': 11, 'december': 12,
            
            # English abbreviations
            'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6,
            'jul': 7, 'aug': 8, 'sep': 9, 'sept': 9, 'oct': 10, 'nov': 11, 'dec': 12,
            
            # Portuguese
            'janeiro': 1, 'fevereiro': 2, 'março': 3, 'abril': 4,
            'maio': 5, 'junho': 6, 'julho': 7, 'agosto': 8,
            'setembro': 9, 'outubro': 10, 'novembro': 11, 'dezembro': 12,
            
            # Spanish
            'enero': 1, 'febrero': 2, 'marzo': 3, 'abril': 4,
            'mayo': 5, 'junio': 6, 'julio': 7, 'agosto': 8,
            'septiembre': 9, 'octubre': 10, 'noviembre': 11, 'diciembre': 12,
            
            # French
            'janvier': 1, 'février': 2, 'mars': 3, 'avril': 4,
            'mai': 5, 'juin': 6, 'juillet': 7, 'août': 8,
            'septembre': 9, 'octobre': 10, 'novembre': 11, 'décembre': 12
        }
        
        # Location mapping for better search results
        self.location_mappings = {
            # Netherlands
            'den haag': 'Kijkduin',
            'the hague': 'Kijkduin', 
            'kijkduin': 'Kijkduin',
            'vogelwijk': 'Kijkduin',
            'scheveningen': 'Scheveningen',
            'amsterdam': 'Amsterdam, Netherlands',
            'rotterdam': 'Rotterdam, Netherlands',
            
            # Switzerland
            'grindelwald': 'Grindelwald 3818, Switzerland',
            'lucerne': 'Lucerne, Switzerland',
            'luzern': 'Lucerne, Switzerland',
            'zurich': 'Zurich, Switzerland',
            'geneva': 'Geneva, Switzerland',
            'interlaken': 'Interlaken, Switzerland',
            'zermatt': 'Zermatt, Switzerland',
            
            # Germany
            'berlin': 'Berlin, Germany',
            'munich': 'Munich, Germany',
            'münchen': 'Munich, Germany',
            'hamburg': 'Hamburg, Germany',
            'cologne': 'Cologne, Germany',
            'köln': 'Cologne, Germany',
            
            # France
            'paris': 'Paris, France',
            'lyon': 'Lyon, France',
            'marseille': 'Marseille, France',
            'nice': 'Nice, France',
            
            # Other common destinations
            'london': 'London, UK',
            'rome': 'Rome, Italy',
            'barcelona': 'Barcelona, Spain',
            'madrid': 'Madrid, Spain'
        }
    
    def parse_itinerary(self, text: str) -> List[Dict[str, Any]]:
        """Parse itinerary text and extract travel segments"""
        segments = []
        lines = text.strip().split('\n')
        
        # Try multiple parsing strategies
        segments.extend(self._parse_numbered_format(lines))
        if not segments:
            segments.extend(self._parse_date_range_format(lines))
        if not segments:
            segments.extend(self._parse_free_form_format(lines))
        
        # Clean and validate segments
        cleaned_segments = []
        for segment in segments:
            if self._validate_segment(segment):
                cleaned_segments.append(segment)
        
        return cleaned_segments
    
    def _parse_numbered_format(self, lines: List[str]) -> List[Dict[str, Any]]:
        """Parse numbered list format (1. Location, 2. Location, etc.)"""
        segments = []
        i = 0
        
        while i < len(lines):
            line = lines[i].strip()
            
            # Look for numbered entries
            location_match = re.match(r'^\d+\.\s*(.+)', line)
            if location_match:
                location_text = location_match.group(1).strip()
                location_name = self._extract_location_name(location_text)
                
                # Look for dates in next few lines
                dates = None
                j = i + 1
                while j < len(lines) and j < i + 5:
                    next_line = lines[j].strip()
                    if not next_line:
                        j += 1
                        continue
                    
                    dates = self._extract_date_range(next_line)
                    if dates:
                        break
                    j += 1
                
                if location_name and dates:
                    start_date, end_date = dates
                    nights = (datetime.strptime(end_date, '%Y-%m-%d') - 
                             datetime.strptime(start_date, '%Y-%m-%d')).days
                    
                    segments.append({
                        'location_name': location_name,
                        'search_term': self._map_location_to_search_term(location_name),
                        'start_date': start_date,
                        'end_date': end_date,
                        'nights': nights,
                        'original_text': location_text
                    })
                
                i = j
            else:
                i += 1
        
        return segments
    
    def _parse_date_range_format(self, lines: List[str]) -> List[Dict[str, Any]]:
        """Parse format with dates in same line as location"""
        segments = []
        
        for line in lines:
            line = line.strip()
            if not line or line.startswith('=') or line.startswith('-'):
                continue
            
            # Look for location followed by date range
            # Pattern: "Location: Date - Date"
            if ':' in line and '-' in line:
                parts = line.split(':', 1)
                if len(parts) == 2:
                    location_text = parts[0].strip()
                    date_text = parts[1].strip()
                    
                    location_name = self._extract_location_name(location_text)
                    dates = self._extract_date_range(date_text)
                    
                    if location_name and dates:
                        start_date, end_date = dates
                        nights = (datetime.strptime(end_date, '%Y-%m-%d') - 
                                 datetime.strptime(start_date, '%Y-%m-%d')).days
                        
                        segments.append({
                            'location_name': location_name,
                            'search_term': self._map_location_to_search_term(location_name),
                            'start_date': start_date,
                            'end_date': end_date,
                            'nights': nights,
                            'original_text': location_text
                        })
        
        return segments
    
    def _parse_free_form_format(self, lines: List[str]) -> List[Dict[str, Any]]:
        """Parse free-form text to extract locations and dates"""
        segments = []
        text = ' '.join(lines)
        
        # Look for date patterns and nearby location names
        date_patterns = [
            r'(\w+\s+\d{1,2},?\s+\d{4})\s*-\s*(\w+\s+\d{1,2},?\s+\d{4})',
            r'(\d{1,2}\/\d{1,2}\/\d{4})\s*-\s*(\d{1,2}\/\d{1,2}\/\d{4})',
            r'(\d{4}-\d{1,2}-\d{1,2})\s*-\s*(\d{4}-\d{1,2}-\d{1,2})'
        ]
        
        for pattern in date_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                start_str = match.group(1)
                end_str = match.group(2)
                
                start_date = self._parse_date_string(start_str)
                end_date = self._parse_date_string(end_str)
                
                if start_date and end_date:
                    # Look for location names near this date range
                    context_start = max(0, match.start() - 100)
                    context_end = min(len(text), match.end() + 100)
                    context = text[context_start:context_end]
                    
                    location_name = self._find_location_in_context(context)
                    if location_name:
                        nights = (datetime.strptime(end_date, '%Y-%m-%d') - 
                                 datetime.strptime(start_date, '%Y-%m-%d')).days
                        
                        segments.append({
                            'location_name': location_name,
                            'search_term': self._map_location_to_search_term(location_name),
                            'start_date': start_date,
                            'end_date': end_date,
                            'nights': nights,
                            'original_text': context.strip()
                        })
        
        return segments
    
    def _extract_location_name(self, text: str) -> Optional[str]:
        """Extract clean location name from text"""
        # Remove common prefixes and suffixes
        text = re.sub(r'^(location:?\s*|\d+\.\s*)', '', text, flags=re.IGNORECASE)
        text = re.sub(r'\s*,?\s*(netherlands|switzerland|germany|france|spain|italy|uk)$', '', text, flags=re.IGNORECASE)
        
        # Extract location before dates or other metadata
        location_match = re.match(r'^([^,]+)', text)
        if location_match:
            return location_match.group(1).strip()
        
        return text.strip() if text.strip() else None
    
    def _extract_date_range(self, text: str) -> Optional[Tuple[str, str]]:
        """Extract start and end dates from text"""
        # Multiple date patterns
        patterns = [
            r'(?:dates?:?\s*)?(\w+\s+\d{1,2},?\s+\d{4})\s*(?:-|to|até)\s*(\w+\s+\d{1,2},?\s+\d{4})',
            r'(\d{1,2}\/\d{1,2}\/\d{4})\s*(?:-|to|até)\s*(\d{1,2}\/\d{1,2}\/\d{4})',
            r'(\d{4}-\d{1,2}-\d{1,2})\s*(?:-|to|até)\s*(\d{4}-\d{1,2}-\d{1,2})'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                start_str = match.group(1)
                end_str = match.group(2)
                
                start_date = self._parse_date_string(start_str)
                end_date = self._parse_date_string(end_str)
                
                if start_date and end_date:
                    return start_date, end_date
        
        return None
    
    def _parse_date_string(self, date_str: str) -> Optional[str]:
        """Parse various date formats to YYYY-MM-DD"""
        date_str = date_str.strip().lower()
        
        # Pattern: "December 23, 2024" or "december 23 2024"
        pattern = r'(\w+)\s+(\d{1,2}),?\s+(\d{4})'
        match = re.search(pattern, date_str)
        if match:
            month_str = match.group(1)
            day = int(match.group(2))
            year = int(match.group(3))
            
            month = self.months.get(month_str)
            if month:
                return f"{year:04d}-{month:02d}-{day:02d}"
        
        # Pattern: "12/23/2024"
        pattern = r'(\d{1,2})\/(\d{1,2})\/(\d{4})'
        match = re.search(pattern, date_str)
        if match:
            month = int(match.group(1))
            day = int(match.group(2))
            year = int(match.group(3))
            return f"{year:04d}-{month:02d}-{day:02d}"
        
        # Pattern: "2024-12-23"
        pattern = r'(\d{4})-(\d{1,2})-(\d{1,2})'
        match = re.search(pattern, date_str)
        if match:
            year = int(match.group(1))
            month = int(match.group(2))
            day = int(match.group(3))
            return f"{year:04d}-{month:02d}-{day:02d}"
        
        return None
    
    def _find_location_in_context(self, text: str) -> Optional[str]:
        """Find location names in context text"""
        # Look for known location patterns
        for location_key in self.location_mappings.keys():
            if location_key in text.lower():
                return location_key.title()
        
        # Look for capitalized words that might be locations
        words = text.split()
        for word in words:
            if word and word[0].isupper() and len(word) > 3:
                # Simple heuristic for location names
                if not word.lower() in ['dates', 'duration', 'nights', 'activities']:
                    return word
        
        return None
    
    def _map_location_to_search_term(self, location_name: str) -> str:
        """Map location name to optimal search term"""
        location_lower = location_name.lower()
        
        # Check exact mappings first
        if location_lower in self.location_mappings:
            return self.location_mappings[location_lower]
        
        # Check partial matches
        for key, value in self.location_mappings.items():
            if key in location_lower or location_lower in key:
                return value
        
        # Default: return original with country suffix if needed
        if ',' not in location_name:
            # Try to infer country
            if any(term in location_lower for term in ['den haag', 'amsterdam', 'rotterdam']):
                return f"{location_name}, Netherlands"
            elif any(term in location_lower for term in ['grindelwald', 'lucerne', 'zurich']):
                return f"{location_name}, Switzerland"
        
        return location_name
    
    def _validate_segment(self, segment: Dict[str, Any]) -> bool:
        """Validate that segment has required fields"""
        required_fields = ['location_name', 'search_term', 'start_date', 'end_date', 'nights']
        return all(field in segment and segment[field] for field in required_fields)

# =============================================================================
# AIRBNB SEARCH AND PROCESSING
# =============================================================================

class AirbnbSearchProcessor:
    def __init__(self):
        self.clp_to_usd_rate = 958.0
    
    def search_location(self, segment: Dict[str, Any], adults: int, children: int) -> Dict[str, List[Dict]]:
        """Search Airbnb for a location using MCP"""
        print(f"🔍 Searching {segment['location_name']} ({segment['start_date']} to {segment['end_date']})...")
        
        try:
            # Call Airbnb MCP search - THIS IS THE ACTUAL MCP CALL
            search_result = mcp__airbnb__airbnb_search(
                location=segment['search_term'],
                checkin=segment['start_date'],
                checkout=segment['end_date'],
                adults=adults,
                children=children,
                ignoreRobotsText=True
            )
            
            # Process results
            listings = self._process_search_results(search_result.get('searchResults', []))
            categorized = self._categorize_by_price(listings)
            
            print(f"   ✅ Found {len(categorized['high_end'])} high-end and {len(categorized['mid_range'])} mid-range options")
            return categorized
            
        except Exception as e:
            print(f"   ❌ Error searching {segment['location_name']}: {e}")
            return {'high_end': [], 'mid_range': []}
    
    def _process_search_results(self, search_results: List[Dict]) -> List[Dict]:
        """Process raw search results into clean listing objects"""
        listings = []
        
        for item in search_results:
            try:
                # Extract price
                price_text = item.get('structuredDisplayPrice', {}).get('explanationData', {}).get('priceDetails', '')
                price_clp = self._extract_price_from_text(price_text)
                price_usd = price_clp / self.clp_to_usd_rate if price_clp > 0 else 0
                
                # Extract rating and reviews
                rating_text = item.get('avgRatingA11yLabel', '')
                rating, reviews = self._extract_rating_info(rating_text)
                
                # Build listing object
                listing = {
                    'id': item.get('id', ''),
                    'url': item.get('url', ''),
                    'name': item.get('demandStayListing', {}).get('description', {}).get('name', {}).get('localizedStringWithTranslationPreference', 'Property'),
                    'price_usd': price_usd,
                    'rating': rating,
                    'reviews': reviews,
                    'badges': item.get('badges', ''),
                    'features': item.get('structuredContent', {}).get('primaryLine', '')
                }
                
                if price_usd > 0:  # Only include listings with valid prices
                    listings.append(listing)
                    
            except Exception as e:
                continue
        
        return listings
    
    def _extract_price_from_text(self, price_text: str) -> float:
        """Extract total price in CLP from price details text"""
        match = re.search(r'\$([0-9,]+)\s+CLP$', price_text)
        if match:
            return float(match.group(1).replace(',', ''))
        return 0
    
    def _extract_rating_info(self, rating_text: str) -> Tuple[Optional[float], Optional[int]]:
        """Extract rating and review count from rating text"""
        rating_match = re.search(r'(\d+\.\d+)\s+out\s+of\s+5', rating_text)
        reviews_match = re.search(r'(\d+)\s+reviews?', rating_text)
        
        rating = float(rating_match.group(1)) if rating_match else None
        reviews = int(reviews_match.group(1)) if reviews_match else None
        
        return rating, reviews
    
    def _categorize_by_price(self, listings: List[Dict]) -> Dict[str, List[Dict]]:
        """Split listings into high-end and mid-range categories"""
        if not listings:
            return {'high_end': [], 'mid_range': []}
        
        # Sort by price descending
        sorted_listings = sorted(listings, key=lambda x: x['price_usd'], reverse=True)
        
        # Split roughly in half, with top half being "high-end"
        mid_point = len(sorted_listings) // 2
        high_end = sorted_listings[:mid_point][:5]  # Top 5
        mid_range = sorted_listings[mid_point:][:5]  # Next 5
        
        return {
            'high_end': high_end,
            'mid_range': mid_range
        }

# =============================================================================
# RESULT FORMATTER
# =============================================================================

class ResultFormatter:
    def format_results(self, all_results: Dict[str, Any], family_config: Dict[str, Any]) -> str:
        """Format all search results into a comprehensive report"""
        lines = []
        lines.append("AIRBNB SEARCH RESULTS - ITINERARY ANALYSIS")
        lines.append("=" * 55)
        lines.append("")
        
        # Family info
        total_people = family_config['adults'] + family_config['children']
        lines.append("Search Parameters:")
        lines.append(f"- Family of {total_people}: {family_config['adults']} adults + {family_config['children']} children")
        if 'children_ages' in family_config:
            ages_str = ', '.join(map(str, family_config['children_ages']))
            lines.append(f"- Children ages: {ages_str}")
        lines.append(f"- Search conducted on {datetime.now().strftime('%B %d, %Y')}")
        lines.append("")
        lines.append("SEARCH RESULTS BY LOCATION:")
        lines.append("")
        
        # Results for each location
        for location_name, data in all_results.items():
            segment = data['segment']
            results = data['results']
            
            # Location header with flag
            flag = self._get_flag_emoji(location_name)
            date_range = f"({segment['start_date']} to {segment['end_date']}, {segment['nights']} nights)"
            
            lines.append(f"{flag} {location_name.upper()} {date_range}")
            lines.append("=" * (len(location_name) + len(date_range) + 4))
            lines.append("")
            
            # High-end options
            lines.append("HIGH-END OPTIONS:")
            for i, listing in enumerate(results['high_end'], 1):
                lines.extend(self._format_single_listing(i, listing))
            
            lines.append("")
            lines.append("MID-RANGE OPTIONS:")
            for i, listing in enumerate(results['mid_range'], 1):
                lines.extend(self._format_single_listing(i, listing))
            
            lines.append("")
        
        # Footer
        lines.append("NOTES:")
        lines.append("- Prices shown in US Dollars (USD)")
        lines.append(f"- Search conducted on {datetime.now().strftime('%B %d, %Y')}")
        lines.append("- Actual availability for exact travel dates may vary")
        lines.append(f"- All properties accommodate {total_people} people ({family_config['adults']} adults + {family_config['children']} children)")
        lines.append("- Searches used ignoreRobotsText=true parameter due to Airbnb restrictions")
        
        return "\n".join(lines)
    
    def _format_single_listing(self, number: int, listing: Dict) -> List[str]:
        """Format a single listing for display"""
        lines = []
        lines.append(f"{number}. {listing['name']}")
        lines.append(f"   - Price: ${listing['price_usd']:,.0f} USD total")
        lines.append(f"   - Link: {listing['url']}")
        
        if listing['rating']:
            review_text = f" ({listing['reviews']} reviews)" if listing['reviews'] else ""
            lines.append(f"   - Rating: ⭐ {listing['rating']}/5{review_text}")
        
        if listing['badges']:
            lines.append(f"   - Badges: {listing['badges']}")
        
        if listing['features']:
            lines.append(f"   - Features: {listing['features']}")
        
        lines.append("")
        return lines
    
    def _get_flag_emoji(self, location_name: str) -> str:
        """Get appropriate flag emoji for location"""
        location_lower = location_name.lower()
        if any(term in location_lower for term in ['netherlands', 'den haag', 'kijkduin', 'amsterdam']):
            return "🇳🇱"
        elif any(term in location_lower for term in ['switzerland', 'grindelwald', 'lucerne', 'zurich']):
            return "🇨🇭"
        elif any(term in location_lower for term in ['germany', 'berlin', 'munich']):
            return "🇩🇪"
        elif any(term in location_lower for term in ['france', 'paris', 'lyon']):
            return "🇫🇷"
        elif any(term in location_lower for term in ['spain', 'barcelona', 'madrid']):
            return "🇪🇸"
        elif any(term in location_lower for term in ['italy', 'rome', 'milan']):
            return "🇮🇹"
        else:
            return "📍"

# =============================================================================
# MAIN WORKFLOW FUNCTION
# =============================================================================

def process_itinerary_and_search():
    """
    MAIN FUNCTION: Complete workflow from itinerary text to formatted results
    
    This function:
    1. Parses the itinerary text intelligently
    2. Extracts locations and dates
    3. Searches Airbnb using MCP for each location
    4. Processes and categorizes results
    5. Generates formatted output file
    
    Simply run this function in Claude Code after pasting your itinerary above!
    """
    
    print("🚀 STARTING ITINERARY-TO-AIRBNB WORKFLOW")
    print("=" * 60)
    print()
    
    # Initialize components
    parser = SmartItineraryParser()
    searcher = AirbnbSearchProcessor()
    formatter = ResultFormatter()
    
    # Step 1: Parse itinerary
    print("📋 Step 1: Parsing itinerary...")
    segments = parser.parse_itinerary(ITINERARY_TEXT)
    
    if not segments:
        print("❌ No travel segments found in itinerary!")
        print("Please check your itinerary format and try again.")
        return
    
    print(f"✅ Found {len(segments)} travel segments:")
    for i, segment in enumerate(segments, 1):
        print(f"   {i}. {segment['location_name']}: {segment['start_date']} to {segment['end_date']} ({segment['nights']} nights)")
        print(f"      Search term: {segment['search_term']}")
    print()
    
    # Step 2: Search each location
    print("🔍 Step 2: Searching Airbnb for each location...")
    all_results = {}
    
    for segment in segments:
        results = searcher.search_location(
            segment, 
            FAMILY_CONFIG['adults'], 
            FAMILY_CONFIG['children']
        )
        
        all_results[segment['location_name']] = {
            'segment': segment,
            'results': results
        }
    
    print()
    
    # Step 3: Format and save results
    print("📄 Step 3: Formatting results...")
    formatted_output = formatter.format_results(all_results, FAMILY_CONFIG)
    
    # Save to file
    output_filename = "airbnb_itinerary_results.txt"
    try:
        with open(output_filename, 'w', encoding='utf-8') as f:
            f.write(formatted_output)
        print(f"✅ Results saved to: {output_filename}")
    except Exception as e:
        print(f"❌ Error saving file: {e}")
        print("Here's your formatted output:")
        print("-" * 60)
        print(formatted_output)
        return
    
    # Show summary
    print()
    print("📊 SUMMARY:")
    for location_name, data in all_results.items():
        results = data['results']
        high_count = len(results['high_end'])
        mid_count = len(results['mid_range'])
        print(f"   {location_name}: {high_count} high-end + {mid_count} mid-range options")
    
    print()
    print("🎉 Workflow completed successfully!")
    print(f"📁 Check {output_filename} for your complete Airbnb search results")
    
    return all_results

# =============================================================================
# QUICK START INSTRUCTIONS
# =============================================================================

def quick_start():
    """
    QUICK START GUIDE:
    
    1. Paste your itinerary text into the ITINERARY_TEXT variable at the top of this file
    2. Update FAMILY_CONFIG if needed (adults, children, ages)
    3. Run: process_itinerary_and_search()
    4. Get your results in airbnb_itinerary_results.txt
    
    The workflow handles various itinerary formats automatically!
    """
    print(__doc__)
    print("To run the workflow, call: process_itinerary_and_search()")

if __name__ == "__main__":
    quick_start()

# =============================================================================
# RUN THE WORKFLOW
# =============================================================================

# Uncomment the line below to run automatically:
# process_itinerary_and_search()