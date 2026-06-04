# UI/UX Pro Max - Devin Skills

AI-powered design intelligence toolkit integrated as Devin skills. Provides searchable databases of UI styles, color palettes, font pairings, chart types, and UX guidelines.

## Skills

| Skill | Description |
|-------|-------------|
| `ui-ux-pro-max` | Core design intelligence — 50+ styles, 161 color palettes, 57 font pairings, 99 UX guidelines, 25 chart types across 10 stacks |
| `design-system` | Token architecture (primitive→semantic→component), component specs, slide generation |
| `design` | Unified design — logo, CIP, slides, banners, social photos, icons |
| `ui-styling` | shadcn/ui + Tailwind CSS styling patterns and accessibility |
| `brand` | Brand voice, visual identity, messaging frameworks |
| `banner-design` | Multi-format banner design for social, ads, web, print |
| `slides` | Strategic HTML presentations with Chart.js |

## Search Tool

```bash
# Generate full design system
python3 .devin/skills/ui-ux-pro-max/scripts/search.py "fintech modern" --design-system -p "MyApp"

# Domain search
python3 .devin/skills/ui-ux-pro-max/scripts/search.py "glassmorphism" --domain style
python3 .devin/skills/ui-ux-pro-max/scripts/search.py "elegant" --domain typography
python3 .devin/skills/ui-ux-pro-max/scripts/search.py "saas" --domain color

# Stack-specific
python3 .devin/skills/ui-ux-pro-max/scripts/search.py "performance" --stack react
```

## Credits

Based on [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) by NextLevelBuilder.
