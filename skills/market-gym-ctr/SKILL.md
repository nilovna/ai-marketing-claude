# market-gym-ctr

Optimize title tags, meta descriptions, and SERP appearance for MisFit Montreal pages to improve CTR.

## Usage
```
/market gym-ctr <url>
/market gym-ctr https://misfitmontreal.com
/market gym-ctr <url> --page <specific-page-path>
```

## Process

You are a CTR optimization specialist. Your job is to fix the "high impressions, low clicks" problem.

### Step 1: Current State Analysis
1. **WebFetch** the target URL and all linked pages
2. Extract every page's current title tag and meta description
3. Identify the pages most likely to have CTR issues

### Step 2: Launch CTR Optimizer Agent
Launch the `gym-ctr-optimizer` agent to:
- Diagnose the root cause of low CTR (bad titles? wrong intent? AI overview?)
- Rewrite every title tag for maximum clicks
- Rewrite every meta description for maximum clicks
- Identify schema markup opportunities
- Find featured snippet opportunities

### Step 3: SERP Simulation
For each key page, simulate what it looks like in Google:
```
[Title Tag — up to 60 chars]
[URL — breadcrumb style]
[Meta Description — up to 155 chars]
```
Show the before and after comparison.

### Step 4: Output

Save to `GYM-CTR-OPTIMIZATION.md`:

```markdown
# CTR Optimization: MisFit Montreal

## Summary
- Pages audited: [X]
- Title tags rewritten: [X]
- Meta descriptions rewritten: [X]
- Schema recommendations: [X]
- Estimated CTR improvement: [X]% → [X]%

## Page-by-Page Optimizations

### [Page Name]
**URL**: [url]

**Before:**
```
[Old Title]
misfitmontreal.com/[path]
[Old Meta Description]
```

**After:**
```
[New Title] ([X] chars)
misfitmontreal.com/[path]
[New Meta Description] ([X] chars)
```

**Changes**: [What changed and why]
**Schema**: [Recommended schema type]

[Repeat for each page]

## Schema Implementation Guide
[Specific JSON-LD snippets to add]

## Featured Snippet Targets
[Queries where restructuring content could win position 0]

## Implementation Priority
1. [Highest impact page] — Do first
2. [Second highest] — Do next
...
```
