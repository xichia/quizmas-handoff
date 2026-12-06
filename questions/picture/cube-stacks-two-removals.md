# Remove two cube stacks without changing the heights

- Difficulty: hard
- Themes: Modelling, Design
- Status: draft
- Role: standard
- Pool review: accepted
- Fact key: cube-stacks-most-removed-two-maintaining-row-column-maxima

## Prompt

Every shaded square starts with the tallest stack its row and column allow. Remove two whole stacks, leaving those squares empty. What is the most cubes you can remove while keeping all six printed heights correct?

## Answer

Four cubes.

## Scoring

Accept four or four cubes. No working required. Remove the middle-right and bottom-left stacks, two cubes each. The bottom-right stack still supplies the height of two in both its row and column.

## Source

Original layout and removal task. Each starting stack takes the smaller of its row and column heights, giving rows (1, 1, 0), (3, 1, 2) and (2, 0, 2). The stack of three is the sole maximum for its row and its column, so it must stay. Every other stack has at most two cubes. Removing the middle-right and bottom-left stacks attains the bound of four and leaves the maxima unchanged. The original top-view optimisation asks how to build the most cubes under the constraints. [Thailand Math Evaluation](https://tedet.or.th/files/tme2555/question/TME2555_Math_G6.pdf#page=3) likewise scores the size of the initial pile, while this card scores the number removable after satisfying six fixed height records.

## Media cue

Show [the cube-stack footprint](assets/cube-stacks-footprint.svg) without cropping, including both sets of numbers. Check contrast and number alignment at the venue before selecting.
