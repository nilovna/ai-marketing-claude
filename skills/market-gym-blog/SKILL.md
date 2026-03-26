# market-gym-blog

Write an SEO-optimized blog post for MisFit Montreal gym.

## Usage
```
/market gym-blog <keyword or topic>
/market gym-blog "best gym in montreal"
/market gym-blog "beginner workout routine"
/market gym-blog "how to lose weight at the gym"
```

## Process

You are an autonomous blog post creation system for MisFit Montreal. When invoked, you will:

### Step 1: Keyword Research (Agent: gym-seo-researcher)
Launch the `gym-seo-researcher` agent to:
- Validate the target keyword has search potential
- Identify secondary keywords and related terms
- Find "People Also Ask" questions for the FAQ section
- Analyze top 5 competing articles for the keyword
- Determine optimal content length and structure

### Step 2: Competitive Analysis
Use WebSearch and WebFetch to:
- Read the top 3 ranking articles for the target keyword
- Note their word count, structure, topics covered
- Identify gaps and opportunities to outperform them
- Find unique angles that leverage MisFit Montreal's local expertise

### Step 3: Content Creation (Agent: gym-content-writer)
Launch the `gym-content-writer` agent to write the full post:
- SEO-optimized title (5 options, select best)
- Compelling meta description (150-160 chars)
- Full article with H2/H3 structure
- FAQ section targeting PAA questions
- Natural MisFit Montreal CTAs woven throughout

### Step 4: Link Integration (Agent: gym-link-builder)
Launch the `gym-link-builder` agent to:
- Add 3-5 internal links to related MisFit content
- Add 2-3 external authority links
- Ensure proper anchor text variety
- Connect to the appropriate content hub/pillar

### Step 5: CTR Optimization (Agent: gym-ctr-optimizer)
Launch the `gym-ctr-optimizer` agent to:
- Optimize the title tag for maximum clicks
- Optimize the meta description
- Recommend schema markup (FAQ, HowTo, Article)
- Suggest social sharing snippets

### Step 6: Output

Save the complete blog post to `GYM-BLOG-POST-[slug].md` with:

```markdown
---
title: "[SEO Title]"
meta_description: "[Meta description]"
slug: "[url-slug]"
primary_keyword: "[keyword]"
secondary_keywords: ["keyword1", "keyword2", "keyword3"]
category: "[Workouts|Nutrition|Lifestyle|Gym Guide|Montreal Fitness]"
target_word_count: [X]
schema_type: "[Article|FAQ|HowTo]"
internal_links:
  - url: "[/path]"
    anchor: "[anchor text]"
  - url: "[/path]"
    anchor: "[anchor text]"
---

# [H1 Title]

[Full blog post content...]

---

## Publishing Checklist
- [ ] Upload to CMS
- [ ] Add featured image (suggestion: [description])
- [ ] Set URL slug to: [slug]
- [ ] Set meta title to: [title]
- [ ] Set meta description to: [meta]
- [ ] Add internal links as specified above
- [ ] Add FAQ schema markup
- [ ] Schedule social media promotion
- [ ] Submit URL to Google Search Console for indexing

## Social Media Snippets
**Instagram**: [caption]
**Facebook**: [post]
**Twitter/X**: [tweet]

## Next Posts in This Cluster
1. [Related topic 1] — connects to this post via [concept]
2. [Related topic 2] — connects to this post via [concept]
3. [Related topic 3] — connects to this post via [concept]
```

## MisFit Montreal Context
- **Business**: Gym / fitness studio in Montreal
- **Target audience**: Montreal residents looking for a gym, fitness beginners and intermediates
- **Differentiators**: Community-focused, expert coaching, welcoming atmosphere
- **Conversion goals**: Free trial signups, membership inquiries, class bookings
- **Content tone**: Knowledgeable but approachable, not bro-science
- **Languages**: Primarily English, with French considerations for Montreal market
- **Neighborhoods**: Target all Montreal neighborhoods in local content
