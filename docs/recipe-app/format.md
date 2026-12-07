# The standard recipe format

What every stored recipe looks like, whatever was pasted. This is the **recommendation** in the
decision tickets [#5](https://github.com/krinya/ai-coding-workshop/issues/5) (fields),
[#6](https://github.com/krinya/ai-coding-workshop/issues/6) (language) and
[#7](https://github.com/krinya/ai-coding-workshop/issues/7) (units); if the room decides otherwise,
the ticket comment wins and this page is updated to match.

## Fields

| Field | Type | Rule |
| --- | --- | --- |
| `title` | text | English; may keep the dish's own name in brackets: "Pannenkoeken (Dutch pancakes)" |
| `description` | text or empty | one or two sentences |
| `servings` | whole number or empty | |
| `total_minutes` | whole number or empty | prep + cooking |
| `ingredients` | list | see below; at least one |
| `steps` | list of text | in order, one action per step, English; at least one |
| `tags` | list of text | lower case, e.g. `dessert`, `vegetarian`, `hungarian` |
| `original_text` | text | exactly what was pasted, so the AI can be re-run later |

Stored with every recipe, not produced by the AI: `owner`, `shared` (default off), `created_at`.

## Ingredients

| Field | Type | Rule |
| --- | --- | --- |
| `amount` | number or empty | empty for "to taste", "a pinch" |
| `unit` | one of the units below, or empty | |
| `name` | text | English, singular or plural as you'd say it: "eggs", "flour" |
| `note` | text or empty | "finely chopped", "a pinch", "room temperature" |

## Units

Only these: `g`, `kg`, `ml`, `l`, `piece`, `°C`, `cm` — or empty.

- Weights in g/kg, volumes in ml/l, oven temperatures in °C (in the step text), lengths in cm.
- 1 tsp = 5 ml, 1 tbsp = 15 ml. A cup of a dry ingredient becomes grams; a cup of liquid, ml.
- Things you count stay counts: `2 piece eggs`.
- Things nobody measures stay empty, with a note: `salt — a pinch`.

## Example

Pasted: *"Pannenkoeken. 2 eieren, 2 kopjes bloem, 2 kopjes melk, snufje zout. Alles door elkaar mengen, dun bakken in de pan."*

```json
{
  "title": "Pannenkoeken (Dutch pancakes)",
  "description": "Thin Dutch pancakes, with syrup or powdered sugar.",
  "servings": 4,
  "total_minutes": 30,
  "ingredients": [
    {"amount": 2, "unit": "piece", "name": "eggs", "note": null},
    {"amount": 250, "unit": "g", "name": "flour", "note": null},
    {"amount": 500, "unit": "ml", "name": "milk", "note": null},
    {"amount": null, "unit": null, "name": "salt", "note": "a pinch"}
  ],
  "steps": [
    "Whisk the eggs with the milk.",
    "Stir in the flour and salt until smooth.",
    "Fry thin pancakes in a hot, lightly oiled pan."
  ],
  "tags": ["dessert", "dutch"],
  "original_text": "Pannenkoeken. 2 eieren, 2 kopjes bloem, 2 kopjes melk, snufje zout. Alles door elkaar mengen, dun bakken in de pan."
}
```
