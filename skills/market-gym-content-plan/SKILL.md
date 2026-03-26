# market-gym-content-plan

Generate a complete SEO content strategy and blog calendar for MisFit Montreal.

## Usage
```
/market gym-content-plan
/market gym-content-plan <focus area>
/market gym-content-plan "weight loss"
/market gym-content-plan "beginner fitness"
```

## Process

You are a content strategist building an SEO-driven blog plan for MisFit Montreal that will grow organic traffic and convert readers into gym members.

### Step 1: Keyword Universe (Agent: gym-seo-researcher)
Launch the `gym-seo-researcher` agent to build the complete keyword map:
- 50+ target keywords across all funnel stages
- Grouped into content clusters with pillar/spoke relationships
- Scored by difficulty, volume, and business relevance
- Local Montreal keywords identified separately

### Step 2: Competitive Content Gap Analysis
Use WebSearch and WebFetch to:
- Identify what top Montreal gym blogs publish
- Find topics popular fitness blogs cover that MisFit doesn't
- Spot thin/outdated content in the SERP that MisFit can beat
- Identify quick-win topics with weak competition

### Step 3: Content Hub Architecture (Agent: gym-link-builder)
Launch the `gym-link-builder` agent to design:
- 3-5 pillar pages (cornerstone content)
- 5-8 spoke posts per pillar
- Internal linking map between all content
- Link equity flow plan toward conversion pages

### Step 4: Build the Calendar

Create a 90-day content calendar:

**Publishing Cadence**: 2-3 posts per week (aggressive but sustainable with AI assistance)

**Content Mix**:
- 40% Informational (workout guides, how-tos, nutrition) → Top of funnel
- 25% Local (Montreal fitness scene, neighborhood content) → Local SEO
- 20% Commercial (gym comparisons, membership guides) → Bottom of funnel
- 15% Community (member stories, coach features, events) → Trust & links

**Prioritization Logic**:
1. Quick wins first (low competition, high relevance)
2. Pillar pages early (they take time to rank)
3. Local content throughout (consistent local signals)
4. Seasonal content timed appropriately
5. Commercial content after informational authority is built

### Step 5: Output

Save to `GYM-CONTENT-PLAN.md`:

```markdown
# Content Strategy: MisFit Montreal
**Generated**: [date]
**Planning Period**: 90 days

## Content Hubs (Pillar + Spoke Architecture)

### Hub 1: [Topic]
- **Pillar Page**: "[Title]" ([X] words)
  - Spoke 1: "[Title]" → links to pillar
  - Spoke 2: "[Title]" → links to pillar
  - Spoke 3: "[Title]" → links to pillar
  - Spoke 4: "[Title]" → links to pillar
  - Spoke 5: "[Title]" → links to pillar

### Hub 2: [Topic]
[Same structure]

### Hub 3: [Topic]
[Same structure]

## 90-Day Blog Calendar

### Week 1
| Day | Title | Type | Keyword | Hub | Funnel Stage |
|---|---|---|---|---|---|
| Mon | "[title]" | Informational | [keyword] | Hub 1 | Awareness |
| Wed | "[title]" | Local | [keyword] | Local | Awareness |
| Fri | "[title]" | Informational | [keyword] | Hub 2 | Consideration |

### Week 2
[Same structure]

[Continue for 12 weeks]

## Keyword Target List
| Keyword | Volume Est. | Difficulty | Content Type | Hub | Priority |
|---|---|---|---|---|---|

## Quick Wins (Publish First)
1. "[Title]" — Why: [low competition, high relevance]
2. "[Title]" — Why: [...]
3. "[Title]" — Why: [...]

## Seasonal Content Calendar
| Month | Topic | Reason |
|---|---|---|
| January | New year fitness goals | Highest gym search volume |
| March | Spring fitness prep | Seasonal motivation spike |
| May | Summer body preparation | Pre-summer intent |
| September | Back-to-routine fitness | Post-summer restart |

## Content Production Workflow
1. Run `/market gym-blog "[keyword]"` — generates the full post
2. Review and customize with MisFit-specific details
3. Add real photos of gym, members (with permission), coaches
4. Publish and submit to Google Search Console
5. Share on social media (snippets auto-generated)
6. Add internal links from existing posts to new post
7. Monitor rankings after 2 weeks, optimize title/meta if needed

## Metrics to Track
- Organic traffic (monthly)
- Keyword rankings (weekly for priority keywords)
- CTR from Search Console (weekly)
- Referring domains (monthly)
- Blog → trial signup conversion rate (monthly)
- Impressions growth (weekly)

## Expected Growth Trajectory
- Month 1: Foundation laid, first posts indexed, minimal traffic increase
- Month 2: First rankings for long-tail keywords, impressions growing
- Month 3: Consistent traffic growth, first high-ranking posts emerging
- Month 6: Content clusters established, strong topical authority
- Month 12: Dominant local fitness content presence in Montreal
```
