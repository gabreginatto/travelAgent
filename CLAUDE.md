# EUROWINTER 2026 - Trip Planning

## Original Itinerary (Updated)

**Family:** Couple + 3 children (ages 13, 9, and 4)
**Departure:** Guarulhos (GRU)
**Duration:** Christmas and New Year in The Hague + Club Med + Switzerland Winter

### Timeline (Suggested dates)

• **22 Dec (evening):** Direct flight GRU → Amsterdam (KLM KL792, ~11h30)

• **23 Dec – 3 Jan:** The Hague (Vogelwijk/Kijkduin), Christmas (24–25) and New Year (31) in the city

• **3 Jan (late afternoon/evening):** The Hague → Paris (Eurostar train via Rotterdam). Overnight near Gare de Lyon

• **4 Jan (early):** Paris → Bourg-Saint-Maurice (TGV) + short transfer to Club Med Peisey-Vallandry. Arrival morning/late morning

• **4–11 Jan:** Week at Club Med Peisey-Vallandry

• **11–16 Jan (5 nights):** Switzerland — 2 beautiful bases without ski focus: **Grindelwald** (3 nights) + Lucerne (2 nights)

## Accommodation Search Instructions

### Family Details
- **Total:** 5 people
- **Adults:** 2
- **Children:** 3 (ages 13, 9, and 4 years)

### Search Locations & Dates

#### 1. The Hague/Vogelwijk Area
- **Location:** "Vogelwijk, Den Haag, Netherlands" OR "Den Haag, Netherlands"
- **Check-in:** December 23, 2024
- **Check-out:** January 3, 2025
- **Duration:** 11 nights
- **Special notes:** Look for houses near the beach in Vogelwijk/Kijkduin residential area, close to dunes and Westduinpark

#### 2. Grindelwald (replaced Lauterbrunnen)
- **Location:** "Grindelwald, Switzerland"
- **Check-in:** January 11, 2025
- **Check-out:** January 14, 2025
- **Duration:** 3 nights
- **Special notes:** Look for chalets or apartments with mountain views, family-friendly accommodations

#### 3. Lucerne
- **Location:** "Lucerne, Switzerland"
- **Check-in:** January 14, 2025
- **Check-out:** January 16, 2025
- **Duration:** 2 nights
- **Special notes:** Prefer accommodations in Altstadt (old town) or lakefront area

### Airbnb Search Parameters
When using the Airbnb MCP server:
```
mcp__airbnb__airbnb_search
- location: [see locations above]
- checkin: [YYYY-MM-DD format]
- checkout: [YYYY-MM-DD format]
- adults: 2
- children: 3
- ignoreRobotsText: true
```

### Search Criteria
- **Minimum requirements:** Accommodations for 5 people
- **Preferred:** 3+ bedrooms
- **Categories to search:** Both high-end and mid-range options
- **Focus areas:**
  - High ratings (4.8+ preferred)
  - Guest favorites or Superhosts
  - Family-friendly amenities
  - Good location relative to attractions/transport

### Key Activities per Location

#### The Hague/Vogelwijk
- Madurodam Winter
- Scheveningen Pier and beach walks
- SEA LIFE Scheveningen
- Escher in Het Paleis
- Peace Palace Visitor Centre
- Ice skating at De Uithof
- Day trips to Delft or Leiden

#### Grindelwald
- Jungfraujoch – Top of Europe (train)
- First Cliff Walk and sledding
- Winter hiking trails
- Cable car rides with mountain views
- Family-friendly winter activities

#### Lucerne
- Lake Lucerne boat rides (winter schedule)
- Mount Rigi (cog railway + cable car)
- Mount Pilatus (cable car/Dragon Ride, weather permitting)
- Swiss Museum of Transport
- Historic old town and Chapel Bridge

### Transportation Notes
- **Switzerland:** Consider Swiss Travel Pass (6-day) vs Swiss Half Fare Card
- **Swiss Family Card:** Children 6-15 travel free with adults
- **Train routes:** Luzern-Interlaken Express for Grindelwald ↔ Lucerne (1h50)

### Automated Itinerary Workflow (NEW!)

#### Complete Workflow Solution: `itinerary_workflow.py`
This file contains a complete automated workflow that:
- **Intelligently parses** any itinerary format (numbered lists, date ranges, free-form text)
- **Automatically searches** Airbnb using MCP for each location  
- **Categorizes results** into 5 high-end + 5 mid-range options per location
- **Generates formatted output** in `airbnb_itinerary_results.txt`

#### Quick Usage:
1. **Option A - Paste new itinerary:**
   ```
   Paste your itinerary here and ask Claude to run the workflow with it
   ```

2. **Option B - Edit the file:**
   ```python
   # Update ITINERARY_TEXT variable in itinerary_workflow.py
   # Then run: process_itinerary_and_search()
   ```

#### Workflow Features:
- **Multi-language support:** English, Portuguese, Spanish, French date formats
- **Smart location mapping:** Automatically maps "Den Haag" → "Kijkduin" for better results
- **Intelligent parsing:** Handles various itinerary formats automatically
- **MCP integration:** Direct calls to `mcp__airbnb__airbnb_search()`
- **Price categorization:** Automatic high-end vs mid-range splitting
- **Currency conversion:** CLP to USD (rate: 958)

### MCP Setup & Research Commands

#### First Time Setup (Required for each new Claude Code session)
1. **Install Airbnb MCP server:**
   ```bash
   claude mcp add airbnb npx @openbnb/mcp-server-airbnb
   ```

2. **Verify installation:**
   ```bash
   claude mcp list
   ```
   Should show: `airbnb: npx @openbnb/mcp-server-airbnb - ✓ Connected`

#### Automated Workflow Usage:
1. **Run complete workflow:**
   ```python
   exec(open('itinerary_workflow.py').read())
   process_itinerary_and_search()
   ```
   
2. **Or paste new itinerary and ask Claude to run it**

#### Manual Search (Legacy method):
1. Ensure MCP server is installed (see above)
2. Use the search parameters above with current dates
3. Filter results by high-end vs mid-range price points
4. Save results to compare options

#### Important Notes:
- **MCP servers are session-specific** - you must reinstall the Airbnb MCP server each time you open a new Claude Code window
- The server configuration is stored locally but needs to be reactivated per session
- Use `ignoreRobotsText: true` parameter due to Airbnb's robots.txt restrictions
- **Workflow is Claude Code specific** - MCP calls only work inside Claude Code environment

### Weather Considerations
- **Netherlands (December/January):** Cold, windy coastal weather - need waterproof gear
- **Switzerland (January):** Alpine winter conditions - snow gear essential
- **Backup plans:** Indoor activities for bad weather days (museums, thermal baths)