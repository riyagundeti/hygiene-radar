# Decision Log

## 04-12-2026 Chose UK data over Indian data
**What:** Using UK Food Standards Agency hygiene ratings.
**Why:** It's the best public restaurant-level inspection data, available free through an API. I couldn't find comparable Indian data at restaurant level.

## 04-12-2026 Started with Westminster
**What:** Pulled one council first before the whole UK.
**Why:** To understand the data on a smaller sample before scaling up. Westminster has a large, varied mix of food businesses.

## 04-12-2026 First pull was cut off at 5,000 rows
**What:** The first download returned exactly 5,000 businesses.
**Why it matters:** That equals the API's page size limit, so the data was likely incomplete. Need pagination to fetch all pages.


# 06-12-26
5,761 pulled, 466 removed (no numeric rating), 5,295 remaining
370 high-risk businesses (6.99%), so the data is imbalanced and needs precision/recall
"Retailers - other" has the highest rate among large groups (9.1%)
Small groups give unreliable percentages
Inspection dates range from 2009 to 2026, with a median of about 1.2 years

