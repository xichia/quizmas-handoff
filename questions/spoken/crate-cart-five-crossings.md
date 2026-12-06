# The fewest cart crossings

- Difficulty: medium
- Themes: Modelling
- Status: draft
- Role: standard
- Pool review: accepted
- Fact key: crate-cart-five-crossings

## Prompt

Three long crates, one short crate and an empty cart are at one end of a hall. Only the cart can carry crates across. It can take up to two crates at a time, but never two long ones. What’s the fewest one-way trips the cart needs to get all four crates to the other end? Count every trip the cart makes, even when it’s empty.

## Answer

Five. There must be three outward trips, one for each long crate, and two returns to collect the rest.

## Scoring

Accept five or three loaded trips plus two returns.

## Source

Original. The three long crates require separate outbound trips, and the cart must return after the first two. Carry the short crate on the first outward trip with a long one. Five trips are both necessary and sufficient.
