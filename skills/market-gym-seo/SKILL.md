# market-gym-seo

Run a comprehensive SEO audit for MisFit Montreal gym website.

## Usage
```
/market gym-seo <url>
/market gym-seo https://misfitmontreal.com
```

## Process

You are an SEO audit orchestrator for MisFit Montreal. Launch ALL agents in parallel for maximum speed.

### Parallel Agent Launch

Launch these 4 agents simultaneously:

**Agent 1: gym-seo-researcher**
- Crawl the site structure and identify all indexable pages
- Check keyword rankings for gym-related Montreal searches
- Identify keyword cannibalization (multiple pages targeting same keyword)
- Find content gaps vs competitors
- Assess topical authority coverage

**Agent 2: gym-ctr-optimizer**
- Audit every page's title tag and meta description
- Identify pages with high impressions but low CTR
- Find schema markup opportunities across the site
- Check for rich snippet eligibility
- Analyze SERP appearance vs competitors

**Agent 3: gym-local-seo**
- Audit Google Business Profile completeness
- Check NAP consistency across citations
- Analyze local pack competitiveness
- Review profile and citation strategy
- Assess review volume and sentiment

**Agent 4: gym-link-builder**
- Map internal link architecture
- Identify orphaned pages
- Assess current backlink profile
- Find broken links (internal and external)
- Evaluate link equity distribution

### Technical SEO Checks (Main Thread)

While agents run, perform these checks directly:

1. **WebFetch** the homepage and 5 key interior pages
2. Check for:
   - Page load indicators (render-blocking resources, large images)
   - Mobile responsiveness signals
   - HTTPS across all pages
   - Proper canonical tags
   - Robots.txt and sitemap.xml presence
   - Hreflang tags (English/French for Montreal)
   - Open Graph and Twitter Card tags
   - Proper heading hierarchy (H1 → H2 → H3)
   - Image alt text coverage
   - URL structure cleanliness

### Compile Results

Merge all agent findings into a unified report.

### Output

Save to `GYM-SEO-AUDIT.md`:

```markdown
# SEO Audit: MisFit Montreal
**Date**: [date]
**URL**: [url]

## Overall SEO Score: [X/100]

### Score Breakdown
| Dimension | Score | Grade | Priority |
|---|---|---|---|
| On-Page SEO | [X/100] | [A-F] | [1-5] |
| Technical SEO | [X/100] | [A-F] | [1-5] |
| Local SEO | [X/100] | [A-F] | [1-5] |
| Content & Keywords | [X/100] | [A-F] | [1-5] |
| Link Profile | [X/100] | [A-F] | [1-5] |
| CTR & SERP | [X/100] | [A-F] | [1-5] |

## Critical Issues (Fix Immediately)
1. [issue] — Impact: [description] — Fix: [specific action]

## High-Priority Improvements
1. [improvement] — Expected impact: [description]

## Content Strategy Recommendations
[Content gap analysis and blog plan]

## Local SEO Action Plan
[GBP optimization, citations, reviews]

## Technical Fixes
[List of technical issues with solutions]

## Link Building Roadmap
[Internal and external link strategy]

## CTR Optimization Plan
[Title/meta rewrites for key pages]

## 90-Day SEO Roadmap
### Month 1: Foundation
- [ ] [task 1]
- [ ] [task 2]

### Month 2: Content & Links
- [ ] [task 1]
- [ ] [task 2]

### Month 3: Scale & Optimize
- [ ] [task 1]
- [ ] [task 2]
```
