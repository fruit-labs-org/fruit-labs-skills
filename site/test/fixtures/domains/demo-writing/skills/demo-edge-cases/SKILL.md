---
name: demo-edge-cases
description: >
  Markdown torture test with a folded description
  over three lines. Use when testing the renderer.
metadata: {"vendor": {"flag": true}}
---

# Edge cases & <script>alert(1)</script>

Paragraph with **bold**, *italic*, _under_score_ words like snake_case_name, ~~gone~~, `code <b>`, a [bad link](javascript:alert(1)), and a bare URL https://example.com/path.
Line two of the same paragraph.

Setext heading
--------------

## Duplicate
## Duplicate

> Quote with a list:
> - one
> - two

- [ ] task open
- [x] task done
- item with nested list
  - nested a
  - nested b
    1. deep one
    2. deep two

3. ordered starting at three
4. four

| Pipe | In code |
|:-----|-------:|
| `a \| b` | right |

<div onclick="evil()">raw html must be escaped</div>

![image](https://example.com/x.png "title")

Link outside the skill: [repo readme](../../../../README.md).

```js
const x = "<not a tag>";
```

***
