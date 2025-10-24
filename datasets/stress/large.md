# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

v

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:

# Stress Test: Mixed Markdown

> This file mixes many Markdown constructs to stress parsers under load.

## Table of Contents

- [Introduction](#introduction)
- [Lists](#lists)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Images and Links](#images-and-links)
- [Long Paragraphs](#long-paragraphs)
- [Footnotes](#footnotes)
- [Task Lists](#task-lists)

## Introduction

This paragraph contains inline elements like **bold**, _italic_, `code`, and [a link](https://example.com). It also includes an inline image: ![alt](https://example.com/img.png "title").

## Lists

- Unordered level 1
  - Level 2 item with `code`
    - Level 3 item with **bold** and _italic_
      1. Nested ordered 1
      2. Nested ordered 2
- Unordered sibling

1. Ordered item one
2. Ordered item two
   1. Sub-item a
   2. Sub-item b

## Code Blocks

```javascript
function fib(n) {
  if (n <= 1) return n;
  return fib(n - 1) + fib(n - 2);
}
console.log(fib(10));
```

```bash
for i in {1..10}; do echo "$i"; done
```

## Tables

| Feature       | Supported | Notes                        |
| ------------- | --------- | ---------------------------- |
| Tables        | yes       | GFM table alignment          |
| Footnotes     | maybe     | Depends on extension         |
| Strikethrough | yes       | ~~deprecated~~ vs <del> HTML |
| Task lists    | yes       | [ ] unchecked / [x] checked  |

## Blockquotes

> A single level quote
>
> > A nested quote with `inline code` and **bold**.

## Images and Links

![placeholder](https://picsum.photos/200/100)
[relative link](../realworld/sample.md)

## Long Paragraphs

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia Curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas adipiscing ante non diam sodales hendrerit.

Repeat paragraph to increase size:
